import jwt from 'jsonwebtoken';
import Usuario from '../models/Usuario.js';

const authMiddleware = async (req, res, next) => {
  let token;
  
  // Verificar se token está no header
  if (req.headers.authorization && req.headers.authorization.startsWith('Bearer')) {
    try {
      // Obter token do header
      token = req.headers.authorization.split(' ')[1];
      
      // Verificar token
      const decoded = jwt.verify(token, process.env.JWT_SECRET);
      
      // Obter usuário do token
      req.user = await Usuario.findById(decoded.id).select('-senha');
      
      next();
    } catch (error) {
      console.error('Token inválido:', error);
      res.status(401).json({ message: 'Não autorizado' });
    }
  }

  if (!token) {
    res.status(401).json({ message: 'Não autorizado, token não fornecido' });
  }
};

export default authMiddleware;