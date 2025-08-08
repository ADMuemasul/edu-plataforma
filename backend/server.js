import express from 'express';
import mongoose from 'mongoose';
import habilidadeRoutes from './routes/habilidadeRoutes.js';
import authRoutes from './routes/authRoutes.js';
import aiRoutes from './routes/aiRoutes.js';

// Não precisa do dotenv - Usaremos o método nativo do Node
const app = express();
app.use(express.json());

// Conexão com MongoDB usando variáveis nativas
const connectDB = async () => {
  try {
    await mongoose.connect(process.env.MONGO_URI);
    console.log('✅ MongoDB conectado com sucesso!');
  } catch (error) {
    console.error('❌ Erro de conexão com MongoDB:', error.message);
    process.exit(1);
  }
};

connectDB();

// Rotas
app.use('/api/auth', authRoutes);
app.use('/api/habilidades', habilidadeRoutes);
app.use('/api/ai', aiRoutes);

// Rota de teste básica
app.get('/', (req, res) => {
  res.send('🚀 API EduPlataforma funcionando!');
});

// Middleware de erro
app.use((err, req, res, next) => {
  console.error(err.stack);
  res.status(500).send('❌ Erro interno do servidor!');
});

const PORT = process.env.PORT || 5000;
app.listen(PORT, () => {
  console.log(`⚡ Servidor rodando na porta ${PORT}`);
});