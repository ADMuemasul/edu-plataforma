"""
Módulo de cálculo de notas melhorado para o sistema EDU Plataforma
"""

from database import db, ResultadoAluno, RespostaAluno, Questao, Caderno, Aluno
from sqlalchemy import func
import math

def calcular_nota_hibrida(aluno_id, caderno_id):
    """
    Calcula a nota híbrida de um aluno em um caderno específico
    Combina correção automática com dados de lançamento manual
    """
    try:
        # Buscar resultado do aluno
        resultado = ResultadoAluno.query.filter_by(
            aluno_id=aluno_id,
            caderno_id=caderno_id
        ).first()
        
        if not resultado:
            return None
        
        # Buscar respostas do aluno
        respostas = RespostaAluno.query.filter_by(
            resultado_id=resultado.id
        ).all()
        
        if not respostas:
            return None
        
        # Calcular acertos
        acertos = 0
        total_questoes = len(respostas)
        
        for resposta in respostas:
            # Buscar questão correspondente
            questao = Questao.query.get(resposta.questao_id)
            if not questao:
                continue
            
            # Verificar se a resposta está correta
            if questao.resposta_correta and resposta.resposta_marcada:
                if questao.resposta_correta.strip().upper() == resposta.resposta_marcada.strip().upper():
                    acertos += 1
        
        # Calcular nota (0-10)
        if total_questoes > 0:
            nota = (acertos / total_questoes) * 10
            return round(nota, 2)
        
        return 0.0

    except Exception as e:
        print(f"[ERROR] Erro ao calcular nota híbrida: {str(e)}")
        return None

def obter_estatisticas_nota(aluno_id, caderno_id):
    """
    Obtém estatísticas detalhadas das notas de um aluno em um caderno
    """
    try:
        # Buscar resultado do aluno
        resultado = ResultadoAluno.query.filter_by(
            aluno_id=aluno_id,
            caderno_id=caderno_id
        ).first()
        
        if not resultado:
            return None
        
        # Buscar respostas do aluno
        respostas = RespostaAluno.query.filter_by(
            resultado_id=resultado.id
        ).all()
        
        if not respostas:
            return None
        
        # Calcular estatísticas
        total_questoes = len(respostas)
        acertos = 0
        erros = 0
        nao_respondidas = 0
        
        detalhes_questoes = []
        
        for resposta in respostas:
            questao = Questao.query.get(resposta.questao_id)
            if not questao:
                continue
            
            status = "não respondida"
            if resposta.resposta_marcada:
                if questao.resposta_correta and questao.resposta_correta.strip().upper() == resposta.resposta_marcada.strip().upper():
                    acertos += 1
                    status = "correta"
                else:
                    erros += 1
                    status = "incorreta"
            else:
                nao_respondidas += 1
            
            detalhes_questoes.append({
                'questao_id': questao.id,
                'numero': questao.numero,
                'componente': questao.componente,
                'resposta_marcada': resposta.resposta_marcada,
                'resposta_correta': questao.resposta_correta,
                'status': status
            })
        
        # Calcular nota
        nota = (acertos / total_questoes) * 10 if total_questoes > 0 else 0
        
        return {
            'nota': round(nota, 2),
            'total_questoes': total_questoes,
            'acertos': acertos,
            'erros': erros,
            'nao_respondidas': nao_respondidas,
            'percentual_acertos': round((acertos / total_questoes) * 100, 2) if total_questoes > 0 else 0,
            'detalhes_questoes': detalhes_questoes
        }
        
    except Exception as e:
        print(f"[ERROR] Erro ao obter estatísticas da nota: {str(e)}")
        return None

def calcular_nota_simples(aluno_id, caderno_id):
    """
    Calcula a nota de forma simples baseada apenas no resultado
    """
    try:
        resultado = ResultadoAluno.query.filter_by(
            aluno_id=aluno_id,
            caderno_id=caderno_id
        ).first()
        
        if not resultado:
            return None
        
        # Se já tem nota calculada, retorna ela
        if resultado.nota is not None:
            return resultado.nota
        
        # Caso contrário, calcula baseado nas respostas
        return calcular_nota_hibrida(aluno_id, caderno_id)
        
    except Exception as e:
        print(f"[ERROR] Erro ao calcular nota simples: {str(e)}")
        return None

def obter_ranking_turma(turma_id, caderno_id):
    """
    Obtém o ranking de uma turma em um caderno específico
    """
    try:
        # Buscar todos os alunos da turma
        alunos = Aluno.query.filter_by(turma_id=turma_id).all()
        
        ranking = []
        for aluno in alunos:
            nota = calcular_nota_hibrida(aluno.id, caderno_id)
            if nota is not None:
                ranking.append({
                    'aluno_id': aluno.id,
                    'nome': aluno.nome,
                    'matricula': aluno.matricula,
                    'nota': nota
                })
        
        # Ordenar por nota (maior para menor)
        ranking.sort(key=lambda x: x['nota'], reverse=True)
        
        return ranking
        
    except Exception as e:
        print(f"[ERROR] Erro ao obter ranking da turma: {str(e)}")
        return [] 