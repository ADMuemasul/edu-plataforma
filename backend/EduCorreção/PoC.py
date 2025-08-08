import cv2
import numpy as np
import fitz
from flask import Flask, request, jsonify, render_template
import os
import utils
import easyocr

# Inicializa o Flask
app = Flask(__name__)

# Inicializar o EasyOCR
reader = easyocr.Reader(['pt'])

# Isso é pra cortar o número da questão da imagem do gabarito para facilitar a identificação dos campos
CM_EM_PIXELS = 20

@app.route('/')
def index():
    """Página principal com interface web"""
    return render_template('index.html')

@app.route('/process_batch', methods=['POST'])
def process_batch():
    """Processa um único arquivo dentro de um lote"""
    try:
        print("🔄 Processando arquivo individual...")
        
        # Verificar se arquivo foi enviado
        if 'files' not in request.files:
            return jsonify({"error": "Nenhum arquivo enviado"}), 400
        
        # Receber parâmetros
        num_quadrilateros = int(request.form.get('num_quadrilateros', 2))
        num_questoes = int(request.form.get('num_questoes', 12))
        num_alternativas = int(request.form.get('num_alternativas', 4))
        
        # Validação dos parâmetros
        if num_questoes not in [10, 11, 12, 24] or num_quadrilateros not in [2, 4] or num_alternativas != 4:
            return jsonify({"error": "Parâmetros inválidos"}), 400
        
        pdf_file = request.files['files']
        if pdf_file.filename == '':
            return jsonify({"error": "Nenhum arquivo selecionado"}), 400
        
        # Salvar arquivo
        pdf_path = os.path.join("uploads", pdf_file.filename)
        pdf_file.save(pdf_path)
        print(f"✅ Arquivo salvo: {pdf_path}")
        
        # Processar PDF
        result = process_single_pdf(pdf_path, num_quadrilateros, num_questoes, num_alternativas)
        
        # Limpar arquivo temporário
        try:
            os.remove(pdf_path)
        except:
            pass
        
        return jsonify(result)
        
    except Exception as e:
        print(f"❌ Erro no processamento: {str(e)}")
        return jsonify({"error": f"Erro interno: {str(e)}"}), 500

def process_single_pdf(pdf_path, num_quadrilateros, num_questoes, num_alternativas):
    """Processa um único arquivo PDF"""
    print(f"📄 Processando: {pdf_path}")
    
    # Abrir o PDF
    document = fitz.open(pdf_path)
    
    if document.page_count > 0:
        page = document[0]
        pix = page.get_pixmap()
        image_path = os.path.join("gabaritos", f"gabarito_{os.path.basename(pdf_path)}.png")
        pix.save(image_path)
        print(f"✅ Imagem extraída: {image_path}")
    else:
        document.close()
        raise Exception("PDF não contém páginas")

    document.close()

    # Carregar a imagem com OpenCV
    img = cv2.imread(image_path)
    if img is None:
        raise Exception("Erro ao carregar imagem")

    print(f"✅ Imagem carregada: {img.shape}")

    # Processo de extração do lote e matrícula
    pictures = utils.splitPictures(img, num_linhas=8, num_colunas=3)
    result = reader.readtext(pictures[2], detail=0)

    if len(result) < 2:
        raise Exception("Não foi possível detectar lote e matrícula")

    lote = result[0] if len(result) > 0 else "N/A"
    registration = result[1] if len(result) > 1 else "N/A"
    print(f"📋 Lote: {lote}, Matrícula: {registration}")

    # Pré-processamento da imagem
    img2 = cv2.imread(image_path)
    altura, largura = img2.shape[:2]
    centro = (largura/2, altura/2)

    #deixando os gabaritos em cima
    matriz = cv2.getRotationMatrix2D(center = centro, angle = 180, scale = 1)
    rota = cv2.warpAffine(src = img2, M=matriz, dsize=(largura, altura))

    #cortando apenas a parte superior (gabaritos)
    metade_altura = altura//2
    parte_superior = rota[:metade_altura, :]

    altura2, largura2 = parte_superior.shape[:2]
    centro2 = (largura2/2, altura2/2)
    matriz2 = cv2.getRotationMatrix2D(center = centro2, angle = 180, scale = 1)
    img_rotacionada = cv2.warpAffine(src = parte_superior, M=matriz2, dsize=(largura2, altura2))

    # Passo 1: Detecção de Texto
    texto = reader.readtext(img_rotacionada)

    # Passo 2: Extrair Pontos para Calcular o Ângulo
    points = []
    for detection in texto:
        box = detection[0]  # Cada caixa é uma lista de pontos
        for pt in box:
            points.append(pt)
            
    # Calcular o ângulo de rotação
    angle = utils.calculate_rotation_angle(points)
    print(f'Ângulo calculado: {angle} graus')

    (h, w) = img_rotacionada.shape[:2]
    center = (w // 2, h // 2)

    matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
    rotated_image = cv2.warpAffine(img_rotacionada, matrix, (w, h), flags=cv2.INTER_NEAREST)
   
    # Converter para escala de cinza
    gray = cv2.cvtColor(rotated_image, cv2.COLOR_BGR2GRAY)
    img_glass = cv2.bilateralFilter(gray, 9, 75, 75)

    # Aplicar detecção de bordas usando Canny
    edges = cv2.Canny(img_glass, 50, 150)

    # Criar kernel para operações morfológicas
    kernel = np.ones((5,5), np.uint8)

    # Aplicar dilatação seguida de erosão (para preencher linhas)
    dilated = cv2.dilate(edges, kernel, iterations=1)

    eroded = cv2.erode(dilated, kernel, iterations=1)

    # Aplicar fechamento morfológico
    closed = cv2.morphologyEx(eroded, cv2.MORPH_CLOSE, kernel)

    # Detectar contornos
    contours, hierarchy = cv2.findContours(closed, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    quadrilaterals = []
    for contour in contours:
        area = cv2.contourArea(contour)

        if 20000 < area < 30000:
            epsilon = 0.02 * cv2.arcLength(contour, True)
            approx = cv2.approxPolyDP(contour, epsilon, True)

            if len(approx) == 4:
                x, y, w, h = cv2.boundingRect(approx)
                quadrilaterals.append((approx, h, x))

    quadrilaterals.sort(key=lambda item: item[1], reverse=True)
    largest_quadrilaterals = quadrilaterals[:num_quadrilateros]
    largest_quadrilaterals.sort(key=lambda item: item[2])

    img_contornos = rotated_image.copy()  # Cria uma cópia da imagem para desenhar os contornos
    cv2.drawContours(img_contornos, [approx for approx, _, _ in largest_quadrilaterals], -1, (255, 0, 0), 2)  #azul
    cv2.imwrite('contornos_quadrilateros.png', img_contornos)

    print(f"✅ {len(largest_quadrilaterals)} quadriláteros detectados")

    # Processar quadriláteros
    respostas = []
    for idx, (approx, h, x) in enumerate(largest_quadrilaterals):
        print(f"\n📋 Processando Bloco {idx + 1}")
        
        # Obter bounding box do quadrilátero
        x, y, w, h = cv2.boundingRect(approx)
        new_x = x + CM_EM_PIXELS
        new_w = w - CM_EM_PIXELS
        img_recorte = rotated_image[y:y + h, new_x:new_x + new_w]
        
        # Definir o caminho do arquivo para salvar cada quadrilátero
        output_path = f"quadrilateral_{idx+1}.png"
        
        # Salvar a imagem do quadrilátero
        cv2.imwrite(output_path, img_recorte)

        img_gray_recorte = cv2.cvtColor(img_recorte, cv2.COLOR_BGR2GRAY)

        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        img_clahe = clahe.apply(img_gray_recorte)

        _, img_otsu = cv2.threshold(img_clahe, 150, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

        # Aplicando dilatação e erosão para melhorar as áreas marcadas
        kernel = np.ones((2, 2), np.uint8)
        img_morph = cv2.morphologyEx(img_otsu, cv2.MORPH_CLOSE, kernel)

        boxes = utils.splitBoxes(img_morph, num_questoes, num_alternativas)
        cv2.imwrite("img_f.png", img_morph)

        my_pixel_val = np.zeros((num_questoes, num_alternativas))
        count_col = 0
        count_row = 0

        for image in boxes:
            total_pixels = cv2.countNonZero(image)
            my_pixel_val[count_row][count_col] = total_pixels

            print(f"Questão {count_row + 1}, Alternativa {count_col + 1}: {total_pixels} pixels")

            count_col += 1
            if count_col == num_alternativas: 
                count_row += 1
                count_col = 0

        marked_indices = []
        num_to_letter = {0: 'A', 1: 'B', 2: 'C', 3: 'D'}

        # Limites específicos para cada alternativa
        # Dá pra fazer uma análise e definir limites específicos com gabaritos em branco
        thresholds = [130, 130, 130, 130]

        # Iterar sobre cada uma das perguntas
        for j in range(num_questoes):
            arr = my_pixel_val[j]
            marked_options = []

            # Verificar quais alternativas excedem os limites definidos
            for i, pixel_value in enumerate(arr):
                    if pixel_value >= thresholds[i]:
                        marked_options.append(i)

            # Converter índices em letras
            if len(marked_options) > 1:
                # Mais de uma marcação
                marked_indices.append("Multiple: " + ", ".join([num_to_letter[i] for i in marked_options]))
            elif len(marked_options) == 1:
                # Apenas uma marcação
                marked_indices.append(num_to_letter[marked_options[0]])
            else:
                # Nenhuma marcação (em branco)
                marked_indices.append("Blank")

        # Adicionar as respostas processadas à lista final
        respostas.append(marked_indices)

    # Limpeza
    try:
        if os.path.exists(image_path):
            os.remove(image_path)
    except:
        pass

    return {"lote": lote, "registration": registration, "answers": respostas}

if __name__ == '__main__':
    if not os.path.exists('uploads'):
        os.makedirs('uploads')
    if not os.path.exists('gabaritos'):
        os.makedirs('gabaritos')
    app.run(debug=True, host='0.0.0.0', port=5000) 