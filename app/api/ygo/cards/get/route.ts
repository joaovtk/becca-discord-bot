import { NextResponse } from 'next/server';
import { dbConnect } from '@/lib/db';
import { CardModel, CardsResponseDto } from '@/model/cards';
import { UserModel } from '@/model/users';

export async function POST(request: Request){
    await dbConnect();
    const body: CardsResponseDto = await request.json();
    const query = await CardModel.findOne({cardId: body.cardId, $and: [{userId: body.userId}]});
    const userQuery = await UserModel.findOne({userId: body.userId});
    if(!query){
        const card = await CardModel.create({
            cardId: body.cardId,
            userId: body.userId,
            imageUrl: body.imageUrl,
            cardName: body.cardName
        });
       if(!userQuery){
          const user = await UserModel.create({
              userId: body.userId,
              daily: "",
              yen: 0
          });
      }
      return new Response(JSON.stringify({"Messsage": "guild has been created", data: card}), {
        status: 200,
        headers: { 'Content-Type': 'application/json' }
      });
    }else {
      return new Response(JSON.stringify({"Messsage": "returning the values ​​to the guild", data: query}), {
        status: 200,
        headers: { 'Content-Type': 'application/json' }
      });
    }
}

