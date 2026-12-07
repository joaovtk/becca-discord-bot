import { NextResponse } from 'next/server';
import { dbConnect } from '@/lib/db';
import { UpdateCardsDto, CardModel } from '@/model/cards';
import { UserModel } from '@/model/users';

export async function POST(request: Request){
    await dbConnect();
    const body: UpdateCardsDto = await request.json();
    const query = await CardModel.findOne({cardId: body.cardId, $and: [{userId: body.userId}]});
    const userQuery = await UserModel.findOne({userId: body.userId});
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

      if(!userQuery){
          const user = await UserModel.create({
              userId: body.userId,
              daily: "",
              yen: 0
          });
        
      }
      return new Response(JSON.stringify({"Messsage": "card and user has been created", data: card}), {
        status: 200,
        headers: { 'Content-Type': 'application/json' }
      });
    }else {
      if(body.cardName || body.cardName == ""){
        await CardModel.updateOne({userId: body.userId, $and: [{cardId: body.cardId}]}, {$set: {cardName: body.cardName}});
        query.cardName = body.cardName;
      }
      
      if(body.imageUrl || body.imageUrl == ""){
        await CardModel.updateOne({userId: body.userId, $and: [{cardId: body.cardId}]}, {$set: {imageUrl: body.imageUrl}});
        query.imageUrl = body.imageUrl;
      }
      
      return new Response(JSON.stringify({"Messsage": "update new values from card", data: query}), {
        status: 200,
        headers: { 'Content-Type': 'application/json' }
      });
    }
}

