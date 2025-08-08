import numpy as np
import cv2
import math

def splitBoxes(img, num_questoes=11, num_alternativas=4):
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
                
            elif i == 2:  # Se for B
                # Cortar 30% da direita e 20% da esquerda
                cut_left = int(width * 0.1)
                cut_right = int(width * 0.8)
                col = col[:, cut_left:cut_right]
                
                # Cortar 10% do topo
                cut_top = int(height * 0.1)
                col = col[cut_top:, :]
                
            elif i == 3:  # Se for B
                # Cortar 30% da direita e 20% da esquerda
                cut_left = int(width * 0.05)
                cut_right = int(width * 0.75)
                col = col[:, cut_left:cut_right]
                
                # Cortar 10% do topo
                cut_top = int(height * 0.15)
                col = col[cut_top:, :]
            
            boxes.append(col)
    
    return boxes

# Função para dividir a imagem em pedaços menores (linhas e colunas dinâmicas)
# Para obter o canto superior direito onde temos o número de caderno e do aluno
def splitPictures(img, num_linhas=8, num_colunas=3):
    # Divide a imagem em "num_linhas" partes na vertical
    rows = np.array_split(img, num_linhas, axis=0)
    pictures = []
    for row in rows:
        # Divide cada linha em "num_colunas" partes na horizontal
        cols = np.array_split(row, num_colunas, axis=1)
        for col in cols:
            pictures.append(col)
    return pictures

# Função para calcular o ângulo de rotação
def calculate_rotation_angle(points):
    # Pontos devem ser uma lista de pontos (x, y)
    if len(points) < 2:
        return 0
    
    # Ajustar uma linha aos pontos
    points = np.array(points, dtype=np.float32)
    [vx, vy, x, y] = cv2.fitLine(points, cv2.DIST_L2, 0, 0.01, 0.01)
    
    # Calcular o ângulo da linha em relação ao eixo horizontal
    angle = math.atan2(vy, vx) * 180.0 / np.pi
    
    return angle
