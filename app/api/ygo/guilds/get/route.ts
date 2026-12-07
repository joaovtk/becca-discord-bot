import { NextResponse } from 'next/server';
import { dbConnect } from '@/lib/db';
import { GuildsResponseDto, GuildModel } from '@/model/guilds';

export async function POST(request: Request){
    await dbConnect();
    const body: GuildsResponseDto = await request.json();
    const query = await GuildModel.findOne({guildId: body.guildId});

    if(!query){
      const guild = await GuildModel.create({
        guildId: body.guildId,
        msgCount: body.msgCount,
        dropEvent: body.dropEvent
      });
      return new Response(JSON.stringify({"Messsage": "guild has been created", data: guild}), {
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

