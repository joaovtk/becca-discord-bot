import { NextResponse } from 'next/server';
import { dbConnect } from '@/lib/db';
import { CardModel, CreateCardsDto } from '@/model/cards';
import { UserModel } from '@/model/users';

export async function POST(request: Request){
    await dbConnect();
    const body: CreateCardsDto = await request.json();
    const query = await CardModel.findOne({cardId: body.cardId, $and: [{userId: body.userId}]});
    
    if(!query){
        const user = await UserModel.create({
            userId: body.userId,
            daily: "",
            yen: 0
        });
        const card = await CardModel.create({
            cardId: body.cardId,
            userId: body.userId,
            imageUrl: body.imageUrl,
            cardName: body.cardName
        });

      return new Response(JSON.stringify({"Messsage": "card and user has been created", cardData: card, userData: user}), {
        status: 200,
        headers: { 'Content-Type': 'application/json' }
      });
    }else {
      return new Response(JSON.stringify({"Messsage": "card already exists", data: query}), {
        status: 200,
        headers: { 'Content-Type': 'application/json' }
      });
    }
}

