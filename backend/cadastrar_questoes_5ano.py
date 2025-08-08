#!/usr/bin/env python3
"""
Script para cadastrar 30 questões do 5º ano com habilidades BNCC
"""

from database import db, Questao, Habilidade, User
from app import app

def cadastrar_questoes_5ano():
    """Cadastrar 30 questões do 5º ano"""
    
    with app.app_context():
        print("📚 Cadastrando 30 questões do 5º ano...")
        print("=" * 50)
        
        # Buscar usuário para associar as questões
        user = User.query.filter_by(email='mateus@admin').first()
        if not user:
            print("❌ Usuário não encontrado")
            return
        
        # Buscar habilidades do 5º ano
        habilidades_5ano = Habilidade.query.filter(
            Habilidade.codigo.like('EF05%')
        ).all()
        
        print(f"Encontradas {len(habilidades_5ano)} habilidades do 5º ano")
        
        # Questões de Matemática (15 questões)
        questoes_matematica = [
            {
                'enunciado': 'João tem 125 reais e quer comprar um brinquedo que custa 89 reais. Quanto dinheiro ele terá após a compra?',
                'alternativa_a': 'R$ 25',
                'alternativa_b': 'R$ 36',
                'alternativa_c': 'R$ 45',
                'alternativa_d': 'R$ 56',
                'resposta_correta': 'B',
                'dificuldade': 'Fácil',
                'habilidade_codigo': 'EF05MA07'
            },
            {
                'enunciado': 'Uma escola tem 8 turmas do 5º ano com 32 alunos cada. Quantos alunos do 5º ano há na escola?',
                'alternativa_a': '240 alunos',
                'alternativa_b': '256 alunos',
                'alternativa_c': '264 alunos',
                'alternativa_d': '280 alunos',
                'resposta_correta': 'B',
                'dificuldade': 'Médio',
                'habilidade_codigo': 'EF05MA08'
            },
            {
                'enunciado': 'Qual é o resultado de 3/4 + 1/4?',
                'alternativa_a': '1/2',
                'alternativa_b': '3/4',
                'alternativa_c': '1',
                'alternativa_d': '4/4',
                'resposta_correta': 'C',
                'dificuldade': 'Fácil',
                'habilidade_codigo': 'EF05MA03'
            },
            {
                'enunciado': 'Maria comprou 3 pacotes de biscoitos por R$ 2,50 cada. Quanto ela gastou no total?',
                'alternativa_a': 'R$ 5,50',
                'alternativa_b': 'R$ 6,00',
                'alternativa_c': 'R$ 7,50',
                'alternativa_d': 'R$ 8,00',
                'resposta_correta': 'C',
                'dificuldade': 'Médio',
                'habilidade_codigo': 'EF05MA08'
            },
            {
                'enunciado': 'Qual é o valor de 25% de 80?',
                'alternativa_a': '15',
                'alternativa_b': '20',
                'alternativa_c': '25',
                'alternativa_d': '30',
                'resposta_correta': 'B',
                'dificuldade': 'Médio',
                'habilidade_codigo': 'EF05MA06'
            },
            {
                'enunciado': 'Um retângulo tem 8 cm de comprimento e 5 cm de largura. Qual é sua área?',
                'alternativa_a': '13 cm²',
                'alternativa_b': '26 cm²',
                'alternativa_c': '40 cm²',
                'alternativa_d': '45 cm²',
                'resposta_correta': 'C',
                'dificuldade': 'Médio',
                'habilidade_codigo': 'EF05MA16'
            },
            {
                'enunciado': 'Qual é o perímetro de um quadrado com 6 cm de lado?',
                'alternativa_a': '12 cm',
                'alternativa_b': '18 cm',
                'alternativa_c': '24 cm',
                'alternativa_d': '36 cm',
                'resposta_correta': 'C',
                'dificuldade': 'Fácil',
                'habilidade_codigo': 'EF05MA16'
            },
            {
                'enunciado': 'Pedro tem 3 camisetas e 4 calças. De quantas formas diferentes ele pode se vestir?',
                'alternativa_a': '7 formas',
                'alternativa_b': '10 formas',
                'alternativa_c': '12 formas',
                'alternativa_d': '15 formas',
                'resposta_correta': 'C',
                'dificuldade': 'Difícil',
                'habilidade_codigo': 'EF05MA09'
            },
            {
                'enunciado': 'Qual é o resultado de 2,5 × 3,2?',
                'alternativa_a': '6,5',
                'alternativa_b': '7,0',
                'alternativa_c': '8,0',
                'alternativa_d': '8,5',
                'resposta_correta': 'C',
                'dificuldade': 'Difícil',
                'habilidade_codigo': 'EF05MA08'
            },
            {
                'enunciado': 'Uma caixa tem 24 lápis. Se 1/3 dos lápis são azuis, quantos lápis azuis há na caixa?',
                'alternativa_a': '6 lápis',
                'alternativa_b': '8 lápis',
                'alternativa_c': '12 lápis',
                'alternativa_d': '16 lápis',
                'resposta_correta': 'B',
                'dificuldade': 'Médio',
                'habilidade_codigo': 'EF05MA03'
            },
            {
                'enunciado': 'Qual é o valor de x na equação: x + 15 = 32?',
                'alternativa_a': '12',
                'alternativa_b': '17',
                'alternativa_c': '22',
                'alternativa_d': '27',
                'resposta_correta': 'B',
                'dificuldade': 'Médio',
                'habilidade_codigo': 'EF05MA11'
            },
            {
                'enunciado': 'Um carro percorre 120 km em 2 horas. Qual é sua velocidade média?',
                'alternativa_a': '40 km/h',
                'alternativa_b': '50 km/h',
                'alternativa_c': '60 km/h',
                'alternativa_d': '70 km/h',
                'resposta_correta': 'C',
                'dificuldade': 'Difícil',
                'habilidade_codigo': 'EF05MA12'
            },
            {
                'enunciado': 'Qual é o volume de um cubo com 4 cm de aresta?',
                'alternativa_a': '16 cm³',
                'alternativa_b': '32 cm³',
                'alternativa_c': '48 cm³',
                'alternativa_d': '64 cm³',
                'resposta_correta': 'D',
                'dificuldade': 'Difícil',
                'habilidade_codigo': 'EF05MA16'
            },
            {
                'enunciado': 'Ana tem R$ 50 e quer dividir igualmente entre 4 amigos. Quanto cada um receberá?',
                'alternativa_a': 'R$ 10,00',
                'alternativa_b': 'R$ 12,00',
                'alternativa_c': 'R$ 12,50',
                'alternativa_d': 'R$ 15,00',
                'resposta_correta': 'C',
                'dificuldade': 'Médio',
                'habilidade_codigo': 'EF05MA08'
            },
            {
                'enunciado': 'Qual é o resultado de 1/2 + 1/3?',
                'alternativa_a': '2/5',
                'alternativa_b': '3/5',
                'alternativa_c': '5/6',
                'alternativa_d': '6/5',
                'resposta_correta': 'C',
                'dificuldade': 'Difícil',
                'habilidade_codigo': 'EF05MA05'
            }
        ]
        
        # Questões de Português (15 questões)
        questoes_portugues = [
            {
                'enunciado': 'Qual é o sujeito da frase: "O gato dorme no sofá"?',
                'alternativa_a': 'O gato',
                'alternativa_b': 'dorme',
                'alternativa_c': 'no sofá',
                'alternativa_d': 'O gato dorme',
                'resposta_correta': 'A',
                'dificuldade': 'Fácil',
                'habilidade_codigo': 'EF05LP03'
            },
            {
                'enunciado': 'Qual é o antônimo da palavra "grande"?',
                'alternativa_a': 'enorme',
                'alternativa_b': 'pequeno',
                'alternativa_c': 'alto',
                'alternativa_d': 'largo',
                'resposta_correta': 'B',
                'dificuldade': 'Fácil',
                'habilidade_codigo': 'EF05LP02'
            },
            {
                'enunciado': 'Complete a frase: "Maria ___ para a escola todos os dias."',
                'alternativa_a': 'vai',
                'alternativa_b': 'vão',
                'alternativa_c': 'vamos',
                'alternativa_d': 'vais',
                'resposta_correta': 'A',
                'dificuldade': 'Médio',
                'habilidade_codigo': 'EF05LP03'
            },
            {
                'enunciado': 'Qual é o plural de "cidadão"?',
                'alternativa_a': 'cidadãos',
                'alternativa_b': 'cidadões',
                'alternativa_c': 'cidadães',
                'alternativa_d': 'cidadãos',
                'resposta_correta': 'A',
                'dificuldade': 'Médio',
                'habilidade_codigo': 'EF05LP08'
            },
            {
                'enunciado': 'Qual é o sinônimo de "alegre"?',
                'alternativa_a': 'triste',
                'alternativa_b': 'feliz',
                'alternativa_c': 'calmo',
                'alternativa_d': 'quieto',
                'resposta_correta': 'B',
                'dificuldade': 'Fácil',
                'habilidade_codigo': 'EF05LP02'
            },
            {
                'enunciado': 'Identifique o verbo na frase: "O pássaro canta na árvore."',
                'alternativa_a': 'O pássaro',
                'alternativa_b': 'canta',
                'alternativa_c': 'na árvore',
                'alternativa_d': 'pássaro',
                'resposta_correta': 'B',
                'dificuldade': 'Fácil',
                'habilidade_codigo': 'EF05LP03'
            },
            {
                'enunciado': 'Qual é o feminino de "ator"?',
                'alternativa_a': 'atriz',
                'alternativa_b': 'atora',
                'alternativa_c': 'atriz',
                'alternativa_d': 'atriz',
                'resposta_correta': 'A',
                'dificuldade': 'Médio',
                'habilidade_codigo': 'EF05LP08'
            },
            {
                'enunciado': 'Complete: "Se eu ___ tempo, eu te ajudaria."',
                'alternativa_a': 'tenho',
                'alternativa_b': 'tivesse',
                'alternativa_c': 'teria',
                'alternativa_d': 'tiver',
                'resposta_correta': 'B',
                'dificuldade': 'Difícil',
                'habilidade_codigo': 'EF05LP07'
            },
            {
                'enunciado': 'Qual é o aumentativo de "casa"?',
                'alternativa_a': 'casinha',
                'alternativa_b': 'casarão',
                'alternativa_c': 'caseira',
                'alternativa_d': 'casal',
                'resposta_correta': 'B',
                'dificuldade': 'Médio',
                'habilidade_codigo': 'EF05LP08'
            },
            {
                'enunciado': 'Identifique a conjunção na frase: "Estudei muito, mas não passei na prova."',
                'alternativa_a': 'Estudei',
                'alternativa_b': 'muito',
                'alternativa_c': 'mas',
                'alternativa_d': 'não',
                'resposta_correta': 'C',
                'dificuldade': 'Médio',
                'habilidade_codigo': 'EF05LP07'
            },
            {
                'enunciado': 'Qual é o diminutivo de "livro"?',
                'alternativa_a': 'livrão',
                'alternativa_b': 'livrinho',
                'alternativa_c': 'livreiro',
                'alternativa_d': 'livraria',
                'resposta_correta': 'B',
                'dificuldade': 'Fácil',
                'habilidade_codigo': 'EF05LP08'
            },
            {
                'enunciado': 'Complete: "___ você estudar, ___ aprenderá."',
                'alternativa_a': 'Se / mais',
                'alternativa_b': 'Se / melhor',
                'alternativa_c': 'Se / mais',
                'alternativa_d': 'Se / mais',
                'resposta_correta': 'B',
                'dificuldade': 'Difícil',
                'habilidade_codigo': 'EF05LP07'
            },
            {
                'enunciado': 'Qual é o plural de "mão"?',
                'alternativa_a': 'mãos',
                'alternativa_b': 'mães',
                'alternativa_c': 'mãos',
                'alternativa_d': 'mãos',
                'resposta_correta': 'A',
                'dificuldade': 'Médio',
                'habilidade_codigo': 'EF05LP08'
            },
            {
                'enunciado': 'Identifique o adjetivo na frase: "A menina bonita sorriu."',
                'alternativa_a': 'A menina',
                'alternativa_b': 'bonita',
                'alternativa_c': 'sorriu',
                'alternativa_d': 'menina',
                'resposta_correta': 'B',
                'dificuldade': 'Fácil',
                'habilidade_codigo': 'EF05LP03'
            },
            {
                'enunciado': 'Qual é o antônimo de "rico"?',
                'alternativa_a': 'pobre',
                'alternativa_b': 'rico',
                'alternativa_c': 'pobre',
                'alternativa_d': 'pobre',
                'resposta_correta': 'A',
                'dificuldade': 'Fácil',
                'habilidade_codigo': 'EF05LP02'
            }
        ]
        
        # Combinar todas as questões
        todas_questoes = questoes_matematica + questoes_portugues
        
        # Cadastrar as questões
        questoes_cadastradas = 0
        
        for i, questao_data in enumerate(todas_questoes, 1):
            try:
                # Buscar habilidade pelo código
                habilidade = Habilidade.query.filter_by(
                    codigo=questao_data['habilidade_codigo']
                ).first()
                
                if not habilidade:
                    print(f"❌ Habilidade {questao_data['habilidade_codigo']} não encontrada")
                    continue
                
                # Criar nova questão
                nova_questao = Questao(
                    enunciado=questao_data['enunciado'],
                    habilidade_id=habilidade.id,
                    ano=5,
                    user_id=user.id,
                    componente='Matemática' if i <= 15 else 'Português',
                    dificuldade=questao_data['dificuldade'],
                    alternativa_a=questao_data['alternativa_a'],
                    alternativa_b=questao_data['alternativa_b'],
                    alternativa_c=questao_data['alternativa_c'],
                    alternativa_d=questao_data['alternativa_d'],
                    resposta_correta=questao_data['resposta_correta']
                )
                
                db.session.add(nova_questao)
                questoes_cadastradas += 1
                
                print(f"✅ Questão {i:2d} cadastrada: {questao_data['habilidade_codigo']} - {questao_data['dificuldade']}")
                
            except Exception as e:
                print(f"❌ Erro ao cadastrar questão {i}: {str(e)}")
        
        # Commit das alterações
        try:
            db.session.commit()
            print(f"\n🎉 Sucesso! {questoes_cadastradas} questões cadastradas do 5º ano")
            print(f"📊 Distribuição:")
            print(f"   - Matemática: {len(questoes_matematica)} questões")
            print(f"   - Português: {len(questoes_portugues)} questões")
            print(f"   - Total: {questoes_cadastradas} questões")
        except Exception as e:
            print(f"❌ Erro ao salvar no banco: {str(e)}")
            db.session.rollback()

if __name__ == "__main__":
    cadastrar_questoes_5ano() 