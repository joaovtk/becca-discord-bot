import { CreateTcgDto, TcgResponseDto, TcgModel } from '@/model/tcg';
import { dbConnect } from '@/lib/db';

export async function POST(request: Request) {
  try {
    await dbConnect();
    const body: CreateTcgDto = await request.json();

    if (body.cardId && body.userId) {
      const existingTcg = await TcgModel.findOne({
        userId: body.userId,
        cardId: body.cardId,
      });

      if (!existingTcg) {
        const tcg = await TcgModel.create({
          cardId: body.cardId,
          userId: body.userId,
          rarity: body.rarity,
        });

        const payload: { message: string; data: TcgResponseDto } = {
          message: 'user reference and letter created',
          data: tcg,
        };

        return new Response(JSON.stringify(payload), {
          status: 201,
          headers: { 'Content-Type': 'application/json' },
        });
      }

      return new Response(
        JSON.stringify({
          message: 'user already exists',
          data: existingTcg,
        }),
        {
          status: 400,
          headers: { 'Content-Type': 'application/json' },
        }
      );
    }

    return new Response(
      JSON.stringify({
        message: 'missing params',
        data: [],
      }),
      {
        status: 400,
        headers: { 'Content-Type': 'application/json' },
      }
    );
  } catch (error) {
    console.error('POST /api/tcg error:', error);
    return new Response(
      JSON.stringify({
        message: 'Internal server error',
        data: [],
      }),
      {
        status: 500,
        headers: { 'Content-Type': 'application/json' },
      }
    );
  }
}