"""
Sistema para preencher o PDF template do usuário com dados dos alunos
"""
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from PyPDF2 import PdfReader, PdfWriter
from io import BytesIO
import uuid

def preencher_pdf_template_usuario(template_path, alunos, caderno, nome_professor):
    """
    Preenche o PDF template do usuário com dados dos alunos
    
    Args:
        template_path: caminho para o PDF template
        alunos: lista de dicionários com dados dos alunos
        caderno: objeto caderno
        nome_professor: nome do professor
    
    Returns:
        BytesIO buffer com o PDF preenchido
    """
    
    # Mapeamento das posições dos campos (baseado na análise)
    # Coordenadas em pontos (1 ponto = 1/72 polegada)
    campos_posicoes = {
        'professor': {'x': 150, 'y': 697},      # Ajustado para depois de "Professor"
        'escola': {'x': 80, 'y': 660},          # Ajustado para depois de "Escola"
        'turno': {'x': 400, 'y': 660},          # Campo Turno
        'nome_aluno': {'x': 200, 'y': 615},     # Ajustado para depois de "Nome completo"
        'serie_turma': {'x': 450, 'y': 613},    # Ajustado para depois de "Série / Turma"
        'data': {'x': 100, 'y': 145}            # Campo para data
    }
    
    buffer_final = BytesIO()
    writer = PdfWriter()
    
    # Ler o template
    with open(template_path, 'rb') as template_file:
        template_reader = PdfReader(template_file)
        template_page = template_reader.pages[0]
        
        for aluno_dados in alunos:
            # Criar uma sobreposição com os dados do aluno
            overlay_buffer = BytesIO()
            c = canvas.Canvas(overlay_buffer, pagesize=A4)
            
            # Extrair dados do aluno
            aluno_nome = aluno_dados['nome']
            turma = aluno_dados['turma']
            escola = aluno_dados['escola']
            
            # Configurar fonte
            c.setFont("Helvetica", 10)
            
            # Preencher campos
            # Professor
            c.drawString(campos_posicoes['professor']['x'], 
                        campos_posicoes['professor']['y'], 
                        nome_professor)
            
            # Escola
            c.drawString(campos_posicoes['escola']['x'], 
                        campos_posicoes['escola']['y'], 
                        escola.nome if escola else 'N/A')
            
            # Turno
            c.drawString(campos_posicoes['turno']['x'], 
                        campos_posicoes['turno']['y'], 
                        turma.turno if turma else 'Manhã')
            
            # Nome do aluno
            c.setFont("Helvetica-Bold", 11)  # Nome em destaque
            c.drawString(campos_posicoes['nome_aluno']['x'], 
                        campos_posicoes['nome_aluno']['y'], 
                        aluno_nome)
            
            # Série/Turma
            c.setFont("Helvetica", 10)
            serie_turma_text = f"{caderno.serie}º ano - {turma.nome if turma else 'A'}"
            c.drawString(campos_posicoes['serie_turma']['x'], 
                        campos_posicoes['serie_turma']['y'], 
                        serie_turma_text)
            
            # Data atual
            from datetime import datetime
            data_hoje = datetime.now().strftime("%d/%m/%Y")
            c.drawString(campos_posicoes['data']['x'], 
                        campos_posicoes['data']['y'], 
                        data_hoje)
            
            # ID único no rodapé (pequeno)
            c.setFont("Courier", 6)
            gabarito_id = str(uuid.uuid4())[:8].upper()
            c.drawString(50, 30, f"ID: {gabarito_id} | ALUNO: {aluno_nome[:30]} | CADERNO: {caderno.id}")
            
            c.save()
            overlay_buffer.seek(0)
            
            # Combinar template com overlay
            overlay_reader = PdfReader(overlay_buffer)
            overlay_page = overlay_reader.pages[0]
            
            # Mesclar as páginas
            template_page.merge_page(overlay_page)
            writer.add_page(template_page)
            
            # Criar nova instância do template para o próximo aluno
            if aluno_dados != alunos[-1]:  # Se não é o último aluno
                template_page = PdfReader(open(template_path, 'rb')).pages[0]
    
    # Salvar o resultado final
    writer.write(buffer_final)
    buffer_final.seek(0)
    return buffer_final

def ajustar_posicoes_campos():
    """
    Função auxiliar para ajustar posições dos campos manualmente
    Útil para calibrar as coordenadas exatas
    """
    
    # Coordenadas baseadas na análise do PDF (sistema de coordenadas PDF)
    # Origem (0,0) no canto inferior esquerdo
    # Altura da página A4 = 842 pontos
    
    print("📍 MAPEAMENTO DE COORDENADAS:")
    print("=" * 40)
    
    campos_detectados = {
        'Professor': {'x_original': 27.5, 'y_original': 145.6},
        'Escola': {'x_original': 26.0, 'y_original': 182.2},
        'Nome': {'x_original': 25.6, 'y_original': 227.2},
        'Série/Turma': {'x_original': 380.0, 'y_original': 229.0}
    }
    
    # Converter coordenadas (pdfplumber usa origem no topo, PDF usa no fundo)
    altura_pagina = 842  # A4 em pontos
    
    for campo, coords in campos_detectados.items():
        y_convertido = altura_pagina - coords['y_original']
        print(f"{campo}:")
        print(f"  Original: ({coords['x_original']:.1f}, {coords['y_original']:.1f})")
        print(f"  PDF: ({coords['x_original']:.1f}, {y_convertido:.1f})")
        print(f"  Posição sugerida para texto: ({coords['x_original'] + 70:.1f}, {y_convertido:.1f})")
        print()
    
    return campos_detectados

def criar_versao_melhorada_com_template(template_path, alunos, caderno, nome_professor):
    """
    Versão melhorada que usa posições mais precisas baseadas no feedback visual
    """
    
    # Posições corrigidas baseadas na nova imagem do usuário
    # Ajustando para posicionar dentro dos campos corretos
    altura_pagina = 842
    campos_posicoes = {
        'professor': {'x': 30, 'y': altura_pagina - 170},   # Dentro do campo Professor
        'escola': {'x': 30, 'y': altura_pagina - 215},       # Dentro do campo Escola
        'turno': {'x': 385, 'y': altura_pagina - 215},       # Dentro do campo Turno
        'nome_aluno': {'x': 30, 'y': altura_pagina - 255},   # Dentro do campo Nome
        'serie_turma': {'x': 385, 'y': altura_pagina - 255}, # Dentro do campo Série
    }
    
    buffer_final = BytesIO()
    writer = PdfWriter()
    
    for aluno_dados in alunos:
        # Ler template fresh para cada aluno
        with open(template_path, 'rb') as template_file:
            template_reader = PdfReader(template_file)
            template_page = template_reader.pages[0]
            
            # Criar overlay
            overlay_buffer = BytesIO()
            c = canvas.Canvas(overlay_buffer, pagesize=A4)
            
            # Dados do aluno
            aluno_nome = aluno_dados['nome']
            turma = aluno_dados['turma']
            escola = aluno_dados['escola']
            
            # Preencher campos com fonte otimizada e negrito
            
            # Professor (negrito, fonte bem legível)
            c.setFont("Helvetica-Bold", 12)
            c.drawString(campos_posicoes['professor']['x'], 
                        campos_posicoes['professor']['y'], 
                        nome_professor[:30])  # Nome do professor
            
            # Escola (negrito, fonte bem legível)
            c.setFont("Helvetica-Bold", 12)
            c.drawString(campos_posicoes['escola']['x'], 
                        campos_posicoes['escola']['y'], 
                        escola.nome[:25] if escola else 'N/A')
            
            # Turno (negrito, fonte bem legível)
            c.setFont("Helvetica-Bold", 12)
            turno_texto = turma.turno if (turma and hasattr(turma, 'turno') and turma.turno) else 'Tarde'
            c.drawString(campos_posicoes['turno']['x'], 
                        campos_posicoes['turno']['y'], 
                        turno_texto)
            
            # Nome do aluno (negrito, fonte destacada)
            c.setFont("Helvetica-Bold", 13)
            c.drawString(campos_posicoes['nome_aluno']['x'], 
                        campos_posicoes['nome_aluno']['y'], 
                        aluno_nome[:40])  # Nome completo do aluno
            
            # Série/Turma (negrito, fonte bem legível)
            c.setFont("Helvetica-Bold", 12)
            # Corrigir formatação da turma
            if turma and hasattr(turma, 'nome') and turma.nome:
                turma_nome = turma.nome.replace('º ANO - ', '').replace('ANO - ', '')  # Remove redundâncias
                serie_text = f"{caderno.serie}º ano - {turma_nome}"
            else:
                serie_text = f"{caderno.serie}º ano - A"
            c.drawString(campos_posicoes['serie_turma']['x'], 
                        campos_posicoes['serie_turma']['y'], 
                        serie_text)
            
            # ID discreto
            c.setFont("Courier", 6)
            gabarito_id = str(uuid.uuid4())[:6].upper()
            c.drawString(20, 20, f"ID:{gabarito_id}")
            
            c.save()
            overlay_buffer.seek(0)
            
            # Combinar
            overlay_reader = PdfReader(overlay_buffer)
            overlay_page = overlay_reader.pages[0]
            template_page.merge_page(overlay_page)
            writer.add_page(template_page)
    
    writer.write(buffer_final)
    buffer_final.seek(0)
    return buffer_final

if __name__ == "__main__":
    # Teste das coordenadas
    ajustar_posicoes_campos() 