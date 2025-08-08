"""
Script para preencher o template de gabarito com dados dos alunos
"""
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm, mm
from reportlab.lib import colors
from io import BytesIO
import uuid

def gerar_gabarito_com_canvas(alunos, caderno, nome_professor):
    """Gera PDF com gabaritos usando canvas direto (sem símbolos Unicode)"""
    
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    
    for i, aluno_dados in enumerate(alunos):
        if i > 0:
            c.showPage()
        
        width, height = A4
        margin_left = 2*cm
        margin_right = width - 2*cm
        margin_top = height - 1.5*cm
        margin_bottom = 1.5*cm
        
        gabarito_id = str(uuid.uuid4())[:8].upper()
        aluno_nome = aluno_dados['nome']
        turma = aluno_dados['turma']
        escola = aluno_dados['escola']
        
        # Título principal
        c.setFont("Helvetica-Bold", 14)
        title = "FOLHA DE RESPOSTA - GABARITO"
        title_width = c.stringWidth(title, "Helvetica-Bold", 14)
        c.drawString((width - title_width) / 2, margin_top - 1*cm, title)
        
        # Linha decorativa
        y_pos = margin_top - 1.5*cm
        c.line(margin_left, y_pos, margin_right, y_pos)
        
        # Cabeçalho
        y_pos -= 0.5*cm
        c.setFont("Helvetica-Bold", 10)
        c.setFillColor(colors.lightgrey)
        c.rect(margin_left, y_pos - 0.5*cm, margin_right - margin_left, 0.5*cm, fill=1, stroke=1)
        c.setFillColor(colors.black)
        c.drawString(margin_left + 0.2*cm, y_pos - 0.3*cm, "DADOS DO ALUNO E AVALIAÇÃO")
        
        # Tabela de dados
        y_pos -= 0.5*cm
        cell_height = 0.6*cm
        col_widths = [3*cm, 6*cm, 3*cm, 4*cm]
        
        rows = [
            ("Professor(a):", nome_professor, "ID Gabarito:", gabarito_id),
            ("Escola:", escola.nome if escola else 'N/A', "Data:", "___/___/______"),
            ("Aluno(a):", aluno_nome, "Série/Ano:", f"{caderno.serie}º ano"),
            ("Turma:", turma.nome if turma else 'N/A', "Turno:", turma.turno if turma else 'N/A'),
            ("Avaliação:", caderno.titulo, "Total Questões:", "20")
        ]
        
        for j, (label1, value1, label2, value2) in enumerate(rows):
            y = y_pos - (j * cell_height)
            
            # Desenhar células
            x_pos = margin_left
            for k, width_col in enumerate(col_widths):
                c.rect(x_pos, y - cell_height, width_col, cell_height, stroke=1)
                x_pos += width_col
            
            # Conteúdo
            c.setFont("Helvetica-Bold", 9)
            c.drawString(margin_left + 0.1*cm, y - 0.4*cm, label1)
            c.drawString(margin_left + col_widths[0] + col_widths[1] + 0.1*cm, y - 0.4*cm, label2)
            
            c.setFont("Helvetica", 9)
            c.drawString(margin_left + col_widths[0] + 0.1*cm, y - 0.4*cm, value1)
            c.drawString(margin_left + col_widths[0] + col_widths[1] + col_widths[2] + 0.1*cm, y - 0.4*cm, value2)
        
        # Instruções
        y_pos -= 4*cm
        c.setFont("Helvetica-Bold", 8)
        c.drawString(margin_left, y_pos, "INSTRUÇÕES:")
        c.setFont("Helvetica", 8)
        c.drawString(margin_left + 2*cm, y_pos, "Preencha completamente os círculos com caneta azul ou preta.")
        
        # Título FOLHA DE RESPOSTAS
        y_pos -= 1*cm
        c.setFont("Helvetica-Bold", 11)
        title_resp = "FOLHA DE RESPOSTAS"
        title_width = c.stringWidth(title_resp, "Helvetica-Bold", 11)
        c.drawString((width - title_width) / 2, y_pos, title_resp)
        
        # Blocos lado a lado
        y_pos -= 0.8*cm
        block1_x = margin_left + 1*cm
        block2_x = block1_x + 7*cm + 1*cm
        cell_width = 1*cm
        cell_height = 0.5*cm
        
        # BLOCO 01
        c.setFont("Helvetica-Bold", 9)
        c.drawString(block1_x + 2*cm, y_pos, "BLOCO 01")
        
        # Cabeçalho bloco 1
        y_current = y_pos - 0.5*cm
        headers = ["", "A", "B", "C", "D"]
        for k, header in enumerate(headers):
            x = block1_x + (k * cell_width)
            if k == 0:
                c.setFillColor(colors.lightgrey)
                c.rect(x, y_current - cell_height, cell_width, cell_height, fill=1, stroke=1)
                c.setFillColor(colors.black)
            else:
                c.rect(x, y_current - cell_height, cell_width, cell_height, stroke=1)
            
            if header:
                text_width = c.stringWidth(header, "Helvetica-Bold", 9)
                c.drawString(x + (cell_width - text_width)/2, y_current - 0.3*cm, header)
        
        # Questões 1-10
        for q in range(1, 11):
            y_current -= cell_height
            c.rect(block1_x, y_current - cell_height, cell_width, cell_height, stroke=1)
            c.setFont("Helvetica", 8)
            num_text = str(q)
            text_width = c.stringWidth(num_text, "Helvetica", 8)
            c.drawString(block1_x + (cell_width - text_width)/2, y_current - 0.3*cm, num_text)
            
            for alt in range(4):
                x = block1_x + ((alt + 1) * cell_width)
                c.rect(x, y_current - cell_height, cell_width, cell_height, stroke=1)
                circle_x = x + cell_width/2
                circle_y = y_current - cell_height/2
                c.circle(circle_x, circle_y, 3*mm, stroke=1, fill=0)
        
        # BLOCO 02
        c.setFont("Helvetica-Bold", 9)
        c.drawString(block2_x + 2*cm, y_pos, "BLOCO 02")
        
        # Cabeçalho bloco 2
        y_current = y_pos - 0.5*cm
        for k, header in enumerate(headers):
            x = block2_x + (k * cell_width)
            if k == 0:
                c.setFillColor(colors.lightgrey)
                c.rect(x, y_current - cell_height, cell_width, cell_height, fill=1, stroke=1)
                c.setFillColor(colors.black)
            else:
                c.rect(x, y_current - cell_height, cell_width, cell_height, stroke=1)
            
            if header:
                text_width = c.stringWidth(header, "Helvetica-Bold", 9)
                c.drawString(x + (cell_width - text_width)/2, y_current - 0.3*cm, header)
        
        # Questões 11-20
        for q in range(11, 21):
            y_current -= cell_height
            c.rect(block2_x, y_current - cell_height, cell_width, cell_height, stroke=1)
            c.setFont("Helvetica", 8)
            num_text = str(q)
            text_width = c.stringWidth(num_text, "Helvetica", 8)
            c.drawString(block2_x + (cell_width - text_width)/2, y_current - 0.3*cm, num_text)
            
            for alt in range(4):
                x = block2_x + ((alt + 1) * cell_width)
                c.rect(x, y_current - cell_height, cell_width, cell_height, stroke=1)
                circle_x = x + cell_width/2
                circle_y = y_current - cell_height/2
                c.circle(circle_x, circle_y, 3*mm, stroke=1, fill=0)
        
        # Código de identificação
        c.setFont("Courier", 8)
        codigo_text = f"ID: {gabarito_id} | ALUNO: {aluno_nome[:30]} | CADERNO: {caderno.id}"
        text_width = c.stringWidth(codigo_text, "Courier", 8)
        c.drawString((width - text_width) / 2, margin_bottom + 0.5*cm, codigo_text)
    
    c.save()
    buffer.seek(0)
    return buffer 