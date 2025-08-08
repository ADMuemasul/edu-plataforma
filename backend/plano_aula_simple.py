import openai
import os
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

# Configurar OpenAI
openai.api_key = os.getenv('OPENAI_API_KEY')

def gerar_plano_com_ia(componente, ano, tema, objetivos, habilidades=None):
    """
    Gera um plano de aula usando OpenAI
    """
    try:
        # Montar o prompt
        habilidades_texto = ""
        if habilidades:
            habilidades_texto = f"\n\nHabilidades BNCC a serem trabalhadas:\n" + "\n".join([f"- {h}" for h in habilidades])
        
        prompt = f"""
        Crie um plano de aula detalhado para:
        
        Componente Curricular: {componente}
        Ano: {ano}
        Tema: {tema}
        
        Objetivos:
        {objetivos}
        {habilidades_texto}
        
        O plano deve incluir:
        1. Título da aula
        2. Objetivos específicos
        3. Recursos necessários
        4. Desenvolvimento da aula (início, desenvolvimento, conclusão)
        5. Avaliação
        6. Sugestões de atividades
        
        Formate o plano de forma clara e organize em seções bem definidas.
        """
        
        # Chamar OpenAI
        client = openai.OpenAI()
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "Você é um assistente especializado em educação e criação de planos de aula seguindo a BNCC."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=1500,
            temperature=0.7
        )
        
        return response.choices[0].message.content.strip()
    
    except Exception as e:
        print(f"Erro ao gerar plano com IA: {e}")
        # Retornar plano modelo em caso de erro
        return f"""
# PLANO DE AULA - {tema}

**Componente:** {componente}
**Ano:** {ano}

## Objetivos
{objetivos}

## Desenvolvimento
Este é um plano modelo. Configure sua chave OpenAI para gerar planos personalizados.

### Início (10 min)
- Apresentação do tema
- Levantamento de conhecimentos prévios

### Desenvolvimento (25 min)
- Explicação do conteúdo
- Atividades práticas
- Discussão em grupo

### Conclusão (10 min)
- Síntese do aprendizado
- Esclarecimento de dúvidas

## Recursos Necessários
- Material didático
- Quadro
- Materiais de apoio

## Avaliação
- Participação nas atividades
- Compreensão do conteúdo
- Avaliação formativa

## Observações
Plano modelo gerado automaticamente.
        """.strip() 