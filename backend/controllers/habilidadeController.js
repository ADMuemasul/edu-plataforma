import Habilidade from '../models/Habilidade.js';

export const criarHabilidade = async (req, res) => {
  try {
    const { codigo, componente, ano, descricao, objetosConhecimento } = req.body;
    
    const novaHabilidade = new Habilidade({
      codigo,
      componente,
      ano,
      descricao,
      objetosConhecimento,
      criadoPor: req.user.id
    });

    await novaHabilidade.save();
    
    res.status(201).json({
      message: 'Habilidade criada com sucesso!',
      habilidade: novaHabilidade
    });
  } catch (error) {
    console.error('Erro ao criar habilidade:', error);
    res.status(500).json({ message: 'Erro no servidor' });
  }
};

export const obterHabilidades = async (req, res) => {
  try {
    const habilidades = await Habilidade.find().populate('criadoPor', 'nome email');
    res.json(habilidades);
  } catch (error) {
    console.error('Erro ao obter habilidades:', error);
    res.status(500).json({ message: 'Erro no servidor' });
  }
};

export const obterHabilidadePorId = async (req, res) => {
  try {
    const habilidade = await Habilidade.findById(req.params.id);
    if (!habilidade) {
      return res.status(404).json({ message: 'Habilidade não encontrada' });
    }
    res.json(habilidade);
  } catch (error) {
    console.error('Erro ao obter habilidade:', error);
    res.status(500).json({ message: 'Erro no servidor' });
  }
};