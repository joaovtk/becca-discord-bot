import { NextResponse } from 'next/server';
import { dbConnect } from '@/lib/db';
import { CardModel, CardsResponseDto } from '@/model/cards';
import { UserModel } from '@/model/users';

export async function POST(request: Request){
    await dbConnect();
    const query = await CardModel.find({});
    console.log(query);
    return new Response(JSON.stringify({"Messsage": "returning the values ​​to all cards", data: query}), {
        status: 200,
        headers: { 'Content-Type': 'application/json' }
    });
    
}

