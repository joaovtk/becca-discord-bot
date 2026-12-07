import { NextResponse } from 'next/server';
import { dbConnect } from '@/lib/db';
import { UpdateGuildsDto, GuildModel } from '@/model/guilds';

export async function POST(request: Request){
    await dbConnect();
    const body: UpdateGuildsDto = await request.json();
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
      if(body.msgCount || body.msgCount == 0){
        await GuildModel.updateOne({guildId: body.guildId}, {$set: {msgCount: body.msgCount}});
        query.msgCount = body.msgCount;
      }
      
      if(body.dropEvent || body.dropEvent == false){
        await GuildModel.updateOne({guildId: body.guildId}, {$set: {dropEvent: body.dropEvent}});
        query.dropEvent = body.dropEvent;
      }
      
      return new Response(JSON.stringify({"Messsage": "update new values from guild", data: query}), {
        status: 200,
        headers: { 'Content-Type': 'application/json' }
      });
    }
}

