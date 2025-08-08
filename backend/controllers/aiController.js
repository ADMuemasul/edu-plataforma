import openai from '../config/openai.js';
import Habilidade from '../models/Habilidade.js';

export const gerarPlanoAula = async (req, res) => {
  try {
    const { habilidadeId } = req.body;
    const habilidade = await Habilidade.findById(habilidadeId);
    
    if (!habilidade) {
      return res.status(404).json({ message: 'Habilidade não encontrada' });
    }

    const prompt = `Crie um plano de aula detalhado para a habilidade ${habilidade.codigo} da BNCC: 
    "${habilidade.descricao}". 
    Público-alvo: Alunos do ${habilidade.ano}º ano.
    Componente: ${habilidade.componente}.
    Inclua: objetivos, atividades, recursos e avaliação.`;

    const response = await openai.chat.completions.create({
      model: "gpt-4-turbo",
      messages: [
        { role: "system", content: "Você é um especialista pedagógico brasileiro" },
        { role: "user", content: prompt }
      ],
      max_tokens: 1500,
      temperature: 0.7,
    });

    const planoAula = response.choices[0].message.content;
    res.json({ planoAula });
  } catch (error) {
    console.error('Erro ao gerar plano de aula:', error);
    res.status(500).json({ message: 'Erro no servidor' });
  }
};

export const gerarProva = async (req, res) => {
  try {
    const { habilidadesIds, nivelDificuldade, quantidadeQuestoes } = req.body;
    
    const habilidades = await Habilidade.find({ _id: { $in: habilidadesIds } });
    if (!habilidades || habilidades.length === 0) {
      return res.status(404).json({ message: 'Habilidades não encontradas' });
    }

    const prompt = `Crie uma prova com ${quantidadeQuestoes} questões sobre as seguintes habilidades da BNCC:
    ${habilidades.map(h => `${h.codigo}: ${h.descricao}`).join('\n')}
    Nível de dificuldade: ${nivelDificuldade}.
    Inclua ${Math.round(quantidadeQuestoes*0.7)} questões objetivas e ${Math.round(quantidadeQuestoes*0.3)} dissertativas.
    Forneça gabarito completo no final.`;

    const response = await openai.chat.completions.create({
      model: "gpt-4-turbo",
      messages: [
        { role: "system", content: "Você é um especialista em avaliações educacionais" },
        { role: "user", content: prompt }
      ],
      max_tokens: 2000,
      temperature: 0.5,
    });

    const prova = response.choices[0].message.content;
    res.json({ prova });
  } catch (error) {
    console.error('Erro ao gerar prova:', error);
    res.status(500).json({ message: 'Erro no servidor' });
  }
};