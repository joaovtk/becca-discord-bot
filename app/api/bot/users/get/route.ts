import { NextResponse } from 'next/server';
import { dbConnect } from '@/lib/db';
import { UserResponseDto, UserModel } from '@/model/users';

export async function POST(request: Request){
    await dbConnect();
    const body: UserResponseDto = await request.json();
    const query = await UserModel.findOne({userId: body.userId});

    if(!query){
      const user = await UserModel.create({
        userId: body.userId,
        daily: body.daily,
        yen: body.yen
      });
      return new Response(JSON.stringify({"Messsage": "user has been created", data: user}), {
        status: 200,
        headers: { 'Content-Type': 'application/json' }
      });
    }else {
      return new Response(JSON.stringify({"Messsage": "returning the values ​​to the user", data: query}), {
        status: 200,
        headers: { 'Content-Type': 'application/json' }
      });
    }
}

