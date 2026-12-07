import { NextResponse } from 'next/server';
import { dbConnect } from '@/lib/db';
import { UserModel } from '@/model/users';

export async function POST(request: Request){
    await dbConnect();
    const query = await UserModel.find({});
    console.log(query);
    return new Response(JSON.stringify({"Messsage": "returning the values ​​to all users", data: query}), {
        status: 200,
        headers: { 'Content-Type': 'application/json' }
    });
}

