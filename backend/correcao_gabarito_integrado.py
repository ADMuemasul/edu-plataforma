#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
SISTEMA DE CORREÇÃO DE GABARITO INTEGRADO
==========================================
Baseado no EduCorreção - Sistema de correção automática 100% funcional
Adaptado para integração com o EDU PLATAFORMA
"""

import cv2
import numpy as np
import fitz
import os
import easyocr
import re
import unicodedata
from datetime import datetime
import math

# Inicializar o EasyOCR
reader = easyocr.Reader(['pt'])

# Constante para cortar o número da questão
CM_EM_PIXELS = 20

def splitBoxes(img, num_questoes=11, num_alternativas=4):
    """Divide a imagem em caixas para cada alternativa de cada questão"""
    # Divide a imagem em "num_questoes" linhas
    rows = np.array_split(img, num_questoes, axis=0)
    boxes = []
    for row in rows:
        # Divide cada linha em "num_alternativas" colunas
        cols = np.array_split(row, num_alternativas, axis=1)
        for i, col in enumerate(cols):
            height, width = col.shape[:2]  # Altura e largura da coluna

            if i == 0:  # Se for A
                # Cortar 30% da direita e 20% da esquerda
                cut_left = int(width * 0.1)
                cut_right = int(width * 0.9)
                col = col[:, cut_left:cut_right]
                
                # Cortar 10% do topo
                cut_top = int(height * 0.15)
                col = col[cut_top:, :]
            
            elif i == 1:  # Se for B
                # Cortar 30% da direita e 20% da esquerda
                cut_left = int(width * 0.15)
                cut_right = int(width * 0.85)
                col = col[:, cut_left:cut_right]
                
                # Cortar 10% do topo
                cut_top = int(height * 0.15)
                col = col[cut_top:, :]
                
            elif i == 2:  # Se for C
                # Cortar 30% da direita e 20% da esquerda
                cut_left = int(width * 0.1)
                cut_right = int(width * 0.8)
                col = col[:, cut_left:cut_right]
                
                # Cortar 10% do topo
                cut_top = int(height * 0.1)
                col = col[cut_top:, :]
                
            elif i == 3:  # Se for D
                # Cortar 30% da direita e 20% da esquerda
                cut_left = int(width * 0.05)
                cut_right = int(width * 0.75)
                col = col[:, cut_left:cut_right]
                
                # Cortar 10% do topo
                cut_top = int(height * 0.15)
                col = col[cut_top:, :]
            
            boxes.append(col)
    
    return boxes

def splitPictures(img, num_linhas=8, num_colunas=3):
    """Divide a imagem em pedaços menores para extrair lote e matrícula"""
    # Divide a imagem em "num_linhas" partes na vertical
    rows = np.array_split(img, num_linhas, axis=0)
    pictures = []
    for row in rows:
        # Divide cada linha em "num_colunas" partes na horizontal
        cols = np.array_split(row, num_colunas, axis=1)
        for col in cols:
            pictures.append(col)
    return pictures

def calculate_rotation_angle(points):
    """Calcula o ângulo de rotação baseado nos pontos de texto detectados"""
    if len(points) < 2:
        return 0
    
    # Ajustar uma linha aos pontos
    points = np.array(points, dtype=np.float32)
    [vx, vy, x, y] = cv2.fitLine(points, cv2.DIST_L2, 0, 0.01, 0.01)
    
    # Calcular o ângulo da linha em relação ao eixo horizontal
    angle = math.atan2(vy, vx) * 180.0 / np.pi
    
    return angle

def sanitize_filename(filename):
    """Sanitiza o nome do arquivo removendo caracteres especiais"""
    # Remove a extensão temporariamente
    name, ext = os.path.splitext(filename)
    
    # Normaliza caracteres Unicode (converte acentos para forma padrão)
    name = unicodedata.normalize('NFKD', name)
    
    # Remove caracteres não-ASCII
    name = name.encode('ascii', 'ignore').decode('ascii')
    
    # Remove caracteres especiais, mantém apenas letras, números, espaços e hífen
    name = re.sub(r'[^a-zA-Z0-9\s\-_]', '', name)
    
    # Substitui múltiplos espaços por um único espaço
    name = re.sub(r'\s+', ' ', name).strip()
    
    # Substitui espaços por underscores
    name = name.replace(' ', '_')
    
    # Limita o tamanho a 50 caracteres
    if len(name) > 50:
        name = name[:50]
    
    # Se o nome ficou vazio, usa timestamp
    if not name:
        name = f"gabarito_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    
    return name + ext

def detect_quadrilaterals_adaptive(contours, num_quadrilateros, num_questoes):
    """Detecta quadriláteros de forma adaptativa baseado no número de questões"""
    print("🔍 Detectando quadriláteros adaptativamente...")
    
    # Calcular limites adaptativos baseados no número de questões
    base_min_area = 18000
    base_max_area = 32000
    
    # Verificar se temos áreas muito grandes (gabaritos de alta resolução)
    max_area_detected = max([cv2.contourArea(c) for c in contours]) if contours else 0
    if max_area_detected > 100000:
        print(f"🔍 Detectado gabarito de alta resolução (área máxima: {max_area_detected:.0f})")
        base_min_area = 80000
        base_max_area = 150000
    elif max_area_detected > 50000:
        print(f"🔍 Detectado gabarito de resolução média (área máxima: {max_area_detected:.0f})")
        base_min_area = 40000
        base_max_area = 80000
    
    # Ajustar limites baseado no número de questões
    if num_questoes == 12:
        area_min = base_min_area * 1.1
        area_max = base_max_area * 1.2
    elif num_questoes == 24:
        area_min = base_min_area * 0.9
        area_max = base_max_area * 1.1
    else:
        area_min = base_min_area
        area_max = base_max_area

    print(f"🎯 Limites de área para {num_questoes} questões: {area_min:.0f} - {area_max:.0f}")
    
    # Tentar diferentes configurações se não encontrar quadriláteros suficientes
    area_configs = [
        (area_min, area_max),
        (area_min * 0.8, area_max * 1.3),
        (area_min * 0.6, area_max * 1.5),
        (area_min * 0.4, area_max * 2.0)
    ]
    
    # Diferentes valores de epsilon para aproximação poligonal
    epsilon_values = [0.02, 0.015, 0.025, 0.01, 0.03]
    
    quadrilaterals = []
    for config_idx, (min_area, max_area) in enumerate(area_configs):
        print(f"🔄 Tentativa {config_idx + 1}: área entre {min_area:.0f} e {max_area:.0f}")
        
        quadrilaterals = []
        
        for contour in contours:
            area = cv2.contourArea(contour)
            
            if min_area < area < max_area:
                # Tentar diferentes valores de epsilon
                for epsilon_factor in epsilon_values:
                    epsilon = epsilon_factor * cv2.arcLength(contour, True)
                    approx = cv2.approxPolyDP(contour, epsilon, True)

                    if len(approx) == 4:
                        # Validações adicionais para garantir que é um quadrilátero válido
                        x, y, w, h = cv2.boundingRect(approx)
                        
                        min_dimension = 50
                        if max_area_detected > 100000:
                            min_dimension = 200
                        elif max_area_detected > 50000:
                            min_dimension = 100
                        
                        if w > min_dimension and h > min_dimension:
                            # Verificar aspect ratio
                            aspect_ratio = w / h
                            if 0.3 < aspect_ratio < 3.0:  # Aspect ratio razoável
                                quadrilaterals.append((approx, h, x, area))
                                break
        
        # Ordenar por área (maiores primeiro) e pegar os melhores
        quadrilaterals.sort(key=lambda x: x[3], reverse=True)
        quadrilaterals = quadrilaterals[:num_quadrilateros]
        
        if len(quadrilaterals) == num_quadrilateros:
            print(f"✅ Encontrados {len(quadrilaterals)} quadriláteros na configuração {config_idx + 1}")
            # Ordenar da esquerda para direita (por coordenada x)
            quadrilaterals.sort(key=lambda x: x[2])
            return quadrilaterals
    
    print(f"⚠️ Apenas {len(quadrilaterals)} quadriláteros encontrados de {num_quadrilateros} esperados")
    return quadrilaterals

def try_alternative_configurations(contours, num_questoes, original_num_quadrilateros):
    """Tenta configurações alternativas quando a detecção original falha"""
    print("🔄 Tentando configurações alternativas...")
    
    alternative_configs = []
    
    if original_num_quadrilateros == 2:
        alternative_configs = [
            (1, "Talvez seja um gabarito com 1 bloco de questões"),
            (4, "Talvez seja um gabarito com 4 blocos menores")
        ]
    elif original_num_quadrilateros == 4:
        alternative_configs = [
            (2, "Talvez seja um gabarito com 2 blocos de questões"),
            (1, "Talvez seja um gabarito com 1 bloco único")
        ]
    elif original_num_quadrilateros == 1:
        alternative_configs = [
            (2, "Talvez seja um gabarito com 2 blocos de questões")
        ]
    
    for alt_num_quad, description in alternative_configs:
        print(f"🔧 Tentando: {alt_num_quad} quadriláteros - {description}")
        
        result = detect_quadrilaterals_adaptive(contours, alt_num_quad, num_questoes)
        
        if len(result) == alt_num_quad:
            print(f"✅ Configuração alternativa funcionou: {alt_num_quad} quadriláteros detectados!")
            return result, alt_num_quad, description
        else:
            print(f"❌ Configuração alternativa falhou: {len(result)}/{alt_num_quad} quadriláteros")
    
    return None, None, None

def processar_gabarito_pdf(pdf_file, num_quadrilateros=4, num_questoes=11, num_alternativas=4):
    """
    Função principal para processar um gabarito PDF
    Baseada no EduCorreção - Sistema 100% funcional
    
    Returns:
        dict: {
            'lote': str,
            'registration': str, 
            'answers': list,
            'success': bool,
            'error': str (se houver erro)
        }
    """
    try:
        print("🚀 INICIANDO CORREÇÃO DE GABARITO - SISTEMA EDUCORREÇÃO")
        print("="*60)
        print(f"📊 Parâmetros: {num_quadrilateros} quadriláteros, {num_questoes} questões, {num_alternativas} alternativas")
        
        # Validar parâmetros
        if num_questoes not in [10, 11, 12, 24]:
            return {"success": False, "error": "Número de questões deve ser 10, 11, 12 ou 24"}
        if num_quadrilateros not in [1, 2, 4]:
            return {"success": False, "error": "Número de quadriláteros deve ser 1, 2 ou 4"}
        if num_alternativas != 4:
            return {"success": False, "error": "Número de alternativas deve ser 4"}
        
        # Criar diretórios necessários
        os.makedirs('uploads', exist_ok=True)
        os.makedirs('gabaritos', exist_ok=True)
        
        # Sanitizar nome do arquivo
        original_filename = pdf_file.filename
        sanitized_filename = sanitize_filename(original_filename)
        print(f"🧹 Nome sanitizado: {original_filename} -> {sanitized_filename}")
        
        # Salvar arquivo PDF
        pdf_path = os.path.join("uploads", sanitized_filename)
        print(f"💾 Salvando arquivo: {pdf_path}")
        pdf_file.save(pdf_path)

        if not os.path.exists(pdf_path):
            return {"success": False, "error": f"Arquivo PDF não foi salvo corretamente: {pdf_path}"}
            
        # Abrir o PDF e extrair primeira página como imagem
        print("📖 Abrindo PDF...")
        try:
            document = fitz.open(pdf_path)
        except Exception as e:
            return {"success": False, "error": f"Erro ao abrir PDF: {str(e)}"}

        if document.page_count == 0:
            document.close()
            return {"success": False, "error": "PDF não contém páginas"}
            
        page = document[0]
        pix = page.get_pixmap()
        
        # Salvar imagem extraída
        image_name = f"gabarito_{os.path.splitext(sanitized_filename)[0]}.png"
        image_path = os.path.join("gabaritos", image_name)
        image_path = os.path.abspath(image_path)
        print(f"🖼️ Salvando imagem em: {image_path}")
        
        try:
            pix.save(image_path)
            print(f"✅ Imagem extraída com sucesso")
        except Exception as e:
            document.close()
            return {"success": False, "error": f"Erro ao salvar imagem: {str(e)}"}

        document.close()

        if not os.path.exists(image_path):
            return {"success": False, "error": f"Imagem não foi criada: {image_path}"}

        # Carregar a imagem com OpenCV
        print("🔍 Carregando imagem para processamento...")
        try:
            img = cv2.imread(image_path, cv2.IMREAD_COLOR)
            if img is None:
                # Tentar diferentes codificações
                print("⚠️ Tentando caminho com codificação diferente...")
                img = cv2.imdecode(np.fromfile(image_path, dtype=np.uint8), cv2.IMREAD_COLOR)
                
                if img is None:
                    # Tentar com caminho em bytes
                    print("⚠️ Tentando carregamento com bytes...")
                    with open(image_path, 'rb') as f:
                        img_bytes = f.read()
                    img_array = np.frombuffer(img_bytes, np.uint8)
                    img = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
        except Exception as e:
            return {"success": False, "error": f"Erro ao carregar imagem com OpenCV: {str(e)}"}

        if img is None:
            return {"success": False, "error": f"OpenCV não conseguiu ler a imagem. Verifique o arquivo: {image_path}"}
            
        print(f"✅ Imagem carregada: {img.shape}")
        
        # Criar cópia para processamento
        img2 = img.copy()

        # ETAPA 1: Extrair lote e matrícula
        print("🎯 Extraindo lote e matrícula...")
        pictures = splitPictures(img, num_linhas=8, num_colunas=3)
        result = reader.readtext(pictures[2], detail=0)

        if len(result) < 2:
            return {"success": False, "error": "Não foi possível detectar lote e matrícula. Verifique a qualidade da imagem"}

        lote = result[0] if len(result) > 0 else None
        registration = result[1] if len(result) > 1 else None

        if not lote or not lote.strip():
            return {"success": False, "error": "Número do lote não encontrado na imagem"}
        if not registration or not registration.strip():
            return {"success": False, "error": "Número de matrícula não encontrado na imagem"}

        print(f"📋 Lote detectado: {lote}")
        print(f"🎓 Matrícula detectada: {registration}")

        # ETAPA 2: Pré-processamento da imagem para correção de rotação
        print("⚙️ Iniciando pré-processamento da imagem...")
        altura, largura = img2.shape[:2]
        centro = (largura/2, altura/2)

        # Rotacionar gabaritos para cima
        matriz = cv2.getRotationMatrix2D(center=centro, angle=180, scale=1)
        rota = cv2.warpAffine(src=img2, M=matriz, dsize=(largura, altura))

        # Cortar apenas a parte superior (gabaritos)
        metade_altura = altura//2
        parte_superior = rota[:metade_altura, :]

        altura2, largura2 = parte_superior.shape[:2]
        centro2 = (largura2/2, altura2/2)
        matriz2 = cv2.getRotationMatrix2D(center=centro2, angle=180, scale=1)
        img_rotacionada = cv2.warpAffine(src=parte_superior, M=matriz2, dsize=(largura2, altura2))

        # ETAPA 3: Detecção de texto para correção de rotação
        print("📝 Detectando texto para correção de rotação...")
        texto = reader.readtext(img_rotacionada)

        # Extrair pontos para calcular o ângulo
        points = []
        for detection in texto:
            box = detection[0]
            for pt in box:
                points.append(pt)
                
        # Calcular o ângulo de rotação
        angle = calculate_rotation_angle(points)
        print(f'📐 Ângulo calculado: {angle} graus')

        (h, w) = img_rotacionada.shape[:2]
        center = (w // 2, h // 2)

        matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
        rotated_image = cv2.warpAffine(img_rotacionada, matrix, (w, h), flags=cv2.INTER_NEAREST)
       
        # ETAPA 4: Processamento de imagem para detecção de contornos
        print("🔧 Processando imagem para detecção de contornos...")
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

        # ETAPA 5: Detectar contornos e quadriláteros
        print("🔍 Detectando quadriláteros...")
        contours, hierarchy = cv2.findContours(closed, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        # Usar detecção adaptativa
        largest_quadrilaterals = detect_quadrilaterals_adaptive(contours, num_quadrilateros, num_questoes)
        original_num_quadrilateros = num_quadrilateros
        alternative_message = ""

        if len(largest_quadrilaterals) != num_quadrilateros:
            print(f"⚠️ Detecção original falhou: {len(largest_quadrilaterals)}/{num_quadrilateros} quadriláteros")
            
            # Tentar configurações alternativas
            alt_result, alt_num_quad, alt_description = try_alternative_configurations(contours, num_questoes, num_quadrilateros)
            
            if alt_result is not None:
                largest_quadrilaterals = alt_result
                num_quadrilateros = alt_num_quad
                alternative_message = f" (Auto-ajustado: {alt_description})"
                print(f"✅ Usando configuração alternativa: {num_quadrilateros} quadriláteros")
            else:
                return {"success": False, "error": f"Esperado {original_num_quadrilateros} quadriláteros, mas apenas {len(largest_quadrilaterals)} foram detectados. Configurações alternativas também falharam. Verifique se o gabarito está bem posicionado e com boa qualidade."}

        # ETAPA 6: Processar quadriláteros e extrair respostas
        print("🎯 Processando respostas...")
        respostas = []
        for idx, (approx, h, x, area) in enumerate(largest_quadrilaterals):
            print(f"📋 Processando bloco {idx + 1}")
            
            # Obter bounding box do quadrilátero
            x, y, w, h = cv2.boundingRect(approx)
            new_x = x + CM_EM_PIXELS
            new_w = w - CM_EM_PIXELS
            img_recorte = rotated_image[y:y + h, new_x:new_x + new_w]

            img_gray_recorte = cv2.cvtColor(img_recorte, cv2.COLOR_BGR2GRAY)

            clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
            img_clahe = clahe.apply(img_gray_recorte)

            _, img_otsu = cv2.threshold(img_clahe, 150, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

            # Aplicar operações morfológicas para melhorar as áreas marcadas
            kernel = np.ones((2, 2), np.uint8)
            img_morph = cv2.morphologyEx(img_otsu, cv2.MORPH_CLOSE, kernel)

            boxes = splitBoxes(img_morph, num_questoes, num_alternativas)

            my_pixel_val = np.zeros((num_questoes, num_alternativas))
            count_col = 0
            count_row = 0

            for image in boxes:
                total_pixels = cv2.countNonZero(image)
                my_pixel_val[count_row][count_col] = total_pixels

                count_col += 1
                if count_col == num_alternativas: 
                    count_row += 1
                    count_col = 0

            marked_indices = []
            num_to_letter = {0: 'A', 1: 'B', 2: 'C', 3: 'D'}

            print(f"\n🔍 Processando Bloco {idx + 1}:")
            
            # Iterar sobre cada uma das perguntas
            for j in range(num_questoes):
                arr = my_pixel_val[j]
                
                # Lógica mais seletiva para duplas marcações
                # Primeiro: identificar marcações realmente sólidas (>= 150 pixels)
                # Segundo: verificar se há múltiplas marcações sólidas
                
                solid_threshold = 150  # Marcação sólida mínima
                multiple_threshold = 180  # Para considerar dupla marcação
                
                # Debug: mostrar valores dos pixels para diagnóstico
                print(f"Questão {j+1:2d} - Pixels: A={arr[0]:4.0f}, B={arr[1]:4.0f}, C={arr[2]:4.0f}, D={arr[3]:4.0f}")
                
                # Identificar marcações sólidas (>= 150 pixels)
                solid_markings = []
                solid_values = []
                
                for i, pixel_value in enumerate(arr):
                    if pixel_value >= solid_threshold:
                        solid_markings.append(i)
                        solid_values.append(pixel_value)
                
                print(f"              Marcações sólidas: {len(solid_markings)} - {[num_to_letter[i] for i in solid_markings]} com {solid_values} pixels")

                # Lógica de decisão refinada
                if len(solid_markings) == 0:
                    # Nenhuma marcação sólida - pegar a mais forte se > 80
                    max_pixel_value = np.max(arr)
                    if max_pixel_value > 80:
                        best_idx = np.argmax(arr)
                        marked_indices.append(num_to_letter[best_idx])
                        print(f"              → Marcação fraca: {num_to_letter[best_idx]} ({max_pixel_value:.0f} pixels)")
                    else:
                        marked_indices.append("Blank")
                        print(f"              → Sem marcação (máximo: {max_pixel_value:.0f} pixels)")
                        
                elif len(solid_markings) == 1:
                    # Apenas uma marcação sólida - caso normal
                    marked_indices.append(num_to_letter[solid_markings[0]])
                    print(f"              → Única: {num_to_letter[solid_markings[0]]} ({solid_values[0]:.0f} pixels)")
                    
                else:
                    # Múltiplas marcações sólidas - verificar se são realmente duplas intencionais
                    max_solid = max(solid_values)
                    second_max_solid = sorted(solid_values, reverse=True)[1]
                    
                    # Critérios para dupla marcação REAL:
                    # 1. Ambas devem ser >= 180 pixels (bem sólidas)
                    # 2. A diferença entre elas não pode ser muito grande (< 2x)
                    if (max_solid >= multiple_threshold and 
                        second_max_solid >= multiple_threshold and
                        max_solid < second_max_solid * 2.0):
                        
                        # Dupla marcação real detectada
                        marked_indices.append("Multiple: " + ", ".join([num_to_letter[i] for i in solid_markings]))
                        print(f"              → Dupla marcação real: {', '.join([num_to_letter[i] for i in solid_markings])} ({max_solid:.0f} e {second_max_solid:.0f} pixels)")
                        
                    else:
                        # Uma é dominante ou a segunda é fraca - escolher a mais forte
                        best_idx = solid_values.index(max_solid)
                        best_option = solid_markings[best_idx]
                        marked_indices.append(num_to_letter[best_option])
                        print(f"              → Dominante: {num_to_letter[best_option]} ({max_solid:.0f} pixels, outras fracas)")

            # Adicionar as respostas processadas à lista final
            respostas.append(marked_indices)
            print(f"✅ Bloco {idx + 1} processado: {len(marked_indices)} questões")
            print(f"📋 Respostas: {' '.join(marked_indices)}")

        print(f"✅ Processamento concluído! Lote: {lote}, Matrícula: {registration}")
        
        # Preparar resposta final
        result_data = {
            "success": True,
            "lote": lote,
            "registration": registration,
            "answers": respostas
        }
        
        if alternative_message:
            result_data["info"] = f"Configuração ajustada automaticamente{alternative_message}"
            print(f"ℹ️ {result_data['info']}")
        
        return result_data

    except Exception as e:
        print(f"❌ Erro durante processamento: {str(e)}")
        import traceback
        traceback.print_exc()
        return {"success": False, "error": f"Erro interno do servidor: {str(e)}"} 