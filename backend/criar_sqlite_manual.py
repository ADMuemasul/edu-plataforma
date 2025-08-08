#!/usr/bin/env python
# -*- coding: utf-8 -*-

import sqlite3
import os
from datetime import datetime

def criar_sqlite_com_planos():
    """Cria banco SQLite com os planos que sabemos que existem"""
    db_path = 'eduplataforma.db'
    
    # Remover banco existente
    if os.path.exists(db_path):
        os.remove(db_path)
    
    print(f"Criando banco SQLite: {db_path}")
    
    # Conectar ao SQLite
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Criar tabela plano_aula
    cursor.execute('''
        CREATE TABLE plano_aula (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo VARCHAR(255) NOT NULL,
            conteudo TEXT NOT NULL,
            user_id INTEGER NOT NULL,
            criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Dados dos planos que vimos no MySQL
    planos_exemplo = [
        {
            'id': 24,
            'titulo': 'Plano de Aula - Grafar e Palavras e Utilizando',
            'conteudo': '''# Plano de Aula: Grafar Palavras e Utilizando

## Objetivo Geral
Este plano de aula tem como objetivo desenvolver as habilidades de escrita e grafia de palavras dos alunos.

## Objetivos Específicos
- Reconhecer a grafia correta das palavras
- Praticar a escrita de palavras utilizando diferentes contextos
- Desenvolver a coordenação motora fina

## Metodologia
1. **Aquecimento**: Revisão de palavras conhecidas
2. **Desenvolvimento**: Exercícios práticos de grafia
3. **Fixação**: Atividades lúdicas com palavras

## Recursos Necessários
- Lousa
- Cadernos
- Lápis
- Fichas com palavras

## Avaliação
A avaliação será contínua, observando a participação e evolução dos alunos durante as atividades.

## Referências
Base Nacional Comum Curricular (BNCC) - Língua Portuguesa''',
            'user_id': 5,
            'criado_em': '2025-06-17 01:49:09'
        },
        {
            'id': 23,
            'titulo': 'Plano de Aula - Segmentar e Palavras e Labas',
            'conteudo': '''# Plano de Aula: Segmentar Palavras e Sílabas

## Objetivo Geral
Desenvolver a consciência fonológica através da segmentação de palavras em sílabas.

## Objetivos Específicos
- Identificar as sílabas que compõem uma palavra
- Praticar a divisão silábica
- Reconhecer padrões silábicos

## Metodologia
1. **Introdução**: Conceito de sílaba
2. **Prática**: Exercícios de divisão silábica
3. **Aplicação**: Jogos com palavras

## Atividades
- Palmas para contar sílabas
- Separação de palavras em cartões
- Criação de novas palavras

## Recursos
- Cartões com palavras
- Material para recorte
- Quadro da sala

## Tempo de Aula
50 minutos

## Avaliação
Observação da participação e compreensão dos conceitos apresentados.''',
            'user_id': 5,
            'criado_em': '2025-06-17 01:48:24'
        },
        {
            'id': 22,
            'titulo': 'Plano de Aula - Diferenciar e Leitura e Textos',
            'conteudo': '''# Plano de Aula: Diferenciar e Leitura de Textos

## Objetivo Geral
Desenvolver a capacidade de diferenciação entre tipos de textos e aprimorar a leitura.

## Objetivos Específicos
- Reconhecer diferentes gêneros textuais
- Identificar características específicas de cada tipo de texto
- Melhorar a fluência na leitura

## Conteúdo Programático
1. Tipos de texto:
   - Narrativo
   - Descritivo
   - Dissertativo
   - Informativo

## Metodologia
- Leitura compartilhada
- Análise de textos diversos
- Discussão em grupo

## Recursos Didáticos
- Livros didáticos
- Textos impressos
- Computador/projetor

## Tempo
2 aulas de 45 minutos

## Avaliação
- Participação nas discussões
- Exercícios de identificação
- Leitura individual''',
            'user_id': 5,
            'criado_em': '2025-06-14 01:44:51'
        },
        {
            'id': 21,
            'titulo': 'Matemática - Operações Básicas',
            'conteudo': '''# Plano de Aula: Operações Matemáticas Básicas

## Objetivo
Consolidar o aprendizado das quatro operações básicas: adição, subtração, multiplicação e divisão.

## Habilidades da BNCC
(EF05MA07) Resolver e elaborar problemas de adição e subtração com números naturais.

## Desenvolvimento
### 1ª Etapa - Revisão (15 min)
- Revisão das operações já aprendidas
- Exercícios rápidos no quadro

### 2ª Etapa - Prática (25 min)
- Resolução de problemas contextualizados
- Trabalho em duplas

### 3ª Etapa - Consolidação (10 min)
- Correção coletiva
- Esclarecimento de dúvidas

## Material Necessário
- Caderno
- Material dourado
- Calculadora (para verificação)

## Tarefa de Casa
Lista com 10 exercícios de operações básicas.''',
            'user_id': 5,
            'criado_em': '2025-06-14 01:40:41'
        },
        {
            'id': 20,
            'titulo': 'Ciências - Sistema Solar',
            'conteudo': '''# Plano de Aula: Sistema Solar

## Objetivos
- Conhecer os planetas do sistema solar
- Compreender a posição da Terra no universo
- Identificar características dos planetas

## Introdução (10 min)
Apresentação do tema através de imagens e vídeos do espaço.

## Desenvolvimento (30 min)
### Atividade 1: Exploração
- Apresentação dos planetas
- Características principais de cada um
- Distâncias do Sol

### Atividade 2: Maquete
- Construção de uma maquete simples do sistema solar
- Trabalho em grupos

## Conclusão (10 min)
- Apresentação dos trabalhos
- Revisão do conteúdo

## Recursos
- Imagens dos planetas
- Materiais para maquete (isopor, tinta, palitos)
- Vídeo educativo

## Avaliação
Participação na construção da maquete e conhecimento demonstrado.''',
            'user_id': 5,
            'criado_em': '2025-06-13 15:30:20'
        }
    ]
    
    # Importar dados
    for plano in planos_exemplo:
        cursor.execute('''
            INSERT INTO plano_aula (id, titulo, conteudo, user_id, criado_em)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            plano['id'],
            plano['titulo'],
            plano['conteudo'],
            plano['user_id'],
            plano['criado_em']
        ))
    
    conn.commit()
    
    # Verificar importação
    cursor.execute('SELECT COUNT(*) FROM plano_aula')
    total = cursor.fetchone()[0]
    
    print(f"✅ Criados {total} planos no SQLite")
    
    # Mostrar planos
    cursor.execute('SELECT id, titulo, user_id, criado_em FROM plano_aula ORDER BY criado_em DESC')
    planos_criados = cursor.fetchall()
    
    print("\nPlanos criados:")
    for plano in planos_criados:
        print(f"  ID: {plano[0]} | Título: {plano[1]} | User: {plano[2]} | Data: {plano[3]}")
    
    conn.close()
    return db_path

if __name__ == "__main__":
    print("🔄 Criando banco SQLite com planos de exemplo...")
    db_path = criar_sqlite_com_planos()
    print(f"\n🎉 Banco SQLite criado: {db_path}")
    print("💡 Configure USE_SQLITE=true para usar este banco") 