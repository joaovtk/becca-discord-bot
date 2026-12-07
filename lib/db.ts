import mongoose from 'mongoose';

const MONGO_URL = process.env.MONGO_URL!;

if (!MONGO_URL) {
  throw new Error('Defina a variável MONGODB_URI no arquivo .env.local');
}

// Cache na variável global do Node para reutilizar a conexão entre requisições
let cached = (global as any).mongoose;

if (!cached) {
  cached = (global as any).mongoose = { conn: null, promise: null };
}

export async function dbConnect() {
  // Se já existe conexão ativa, retorna ela imediatamente
  if (cached.conn) {
    return cached.conn;
  }

  // Se ainda não iniciou a conexão, cria a promise uma única vez
  if (!cached.promise) {
    cached.promise = mongoose.connect(MONGO_URL, {
      bufferCommands: false,
    });
  }

  try {
    cached.conn = await cached.promise;
  } catch (e) {
    cached.promise = null;
    throw e;
  }

  return cached.conn;
}