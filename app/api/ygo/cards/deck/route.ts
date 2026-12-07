import { NextResponse } from 'next/server';
import { dbConnect } from '@/lib/db';
import { CardModel, CardsResponseDto } from '@/model/cards';
import { UserModel } from '@/model/users';

export async function POST(request: Request){
    await dbConnect();
    const body: CardsResponseDto = await request.json();
    const query = await CardModel.find({userId: body.userId});
    const userQuery = await UserModel.findOne({userId: body.userId});
    if(!userQuery){
        const user = await UserModel.create({
            userId: body.userId,
            daily: "",
            yen: 0
        });
    }
    return new Response(JSON.stringify({"Messsage": "returning the values ​​to the deck", data: query}), {
        status: 200,
        headers: { 'Content-Type': 'application/json' }
    });
    
}

