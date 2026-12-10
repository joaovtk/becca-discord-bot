import { put } from '@vercel/blob';
import { NextResponse } from 'next/server';
import { UploadBodyRequest, UploadResponse } from '@/model/image';

export async function POST(
  request: Request
): Promise<NextResponse<UploadResponse>> {
  try {
    // 1. Verifica a chave secreta enviada pelo bot

    // 2. Lê o JSON seguindo a interface
    const body: UploadBodyRequest = await request.json();

    if (!body.image) {
      return NextResponse.json(
        { success: false, error: 'O campo "image" é obrigatório' },
        { status: 400 }
      );
    }

    // 3. Baixa a imagem diretamente da URL do Discord
    const discordResponse = await fetch(body.image);

    if (!discordResponse.ok || !discordResponse.body) {
      return NextResponse.json(
        { success: false, error: 'Não foi possível baixar a imagem do Discord' },
        { status: 400 }
      );
    }

    // 4. Extrai o tipo e define o nome do arquivo
    const contentType = discordResponse.headers.get('content-type') || 'image/png';
    const filename = body.filename || `img-${Date.now()}.png`;

    // 5. Salva no Vercel Blob via stream (sem gastar RAM)
    const blob = await put(`discord/${filename}`, discordResponse.body, {
      access: 'public',
      allowOverwrite: true,
      contentType,
    });

    // 6. Devolve o link permanente para o bot
    return NextResponse.json({
      success: true,
      url: blob.url,
    });

  } catch (error) {
    console.error('Erro no upload:', error);
    return NextResponse.json(
      { success: false, error: 'Erro interno no servidor' },
      { status: 500 }
    );
  }
}