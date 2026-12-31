import { NextResponse } from 'next/server';
import { dbConnect } from '@/lib/db';
import { UpdateUserDto, UserModel } from '@/model/users';

export async function POST(request: Request){
    await dbConnect();
    const body: UpdateUserDto = await request.json();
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
      if(body.daily || body.daily == ""){
        await UserModel.updateOne({userId: body.userId}, {$set: {daily: body.daily}});
        query.daily = body.daily;
      }
      
      if(body.yen || body.yen == 0){
        await UserModel.updateOne({userId: body.userId}, {$set: {yen: body.yen}});
        query.yen = body.yen;
      }
      
      return new Response(JSON.stringify({"Messsage": "update new values from user", data: query}), {
        status: 200,
        headers: { 'Content-Type': 'application/json' }
      });
    }
}

