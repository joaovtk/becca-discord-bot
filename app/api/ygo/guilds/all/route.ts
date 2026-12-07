import { NextResponse } from 'next/server';
import { dbConnect } from '@/lib/db';
import { GuildModel } from '@/model/guilds';

export async function POST(request: Request){
    await dbConnect();
    const query = await GuildModel.find({});
    console.log(query);
    return new Response(JSON.stringify({"Messsage": "returning the values ​​to all guilds", data: query}), {
        status: 200,
        headers: { 'Content-Type': 'application/json' }
    });
}

