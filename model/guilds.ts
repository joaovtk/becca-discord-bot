import mongoose, { Model, mongo, Schema } from "mongoose";

export interface IGuilds {
    readonly guildId: String,
    msgCount?: number,
    dropEvent?: boolean 
}
export interface CreateGuildsDto extends Pick<IGuilds, "guildId" | "msgCount" | "dropEvent">{}
export interface UpdateGuildsDto extends Pick<IGuilds, "guildId" | "msgCount" | "dropEvent">{}
export interface GuildsResponseDto extends IGuilds{}

export class Guilds extends Schema<IGuilds>{
    constructor(){
        super({
            guildId: {type: String, required: true, get: (value: String) => value, set: (value: String) => (value)},
            msgCount: {type: Number, required: false, get: (value: number) => value, set: (value: number) => (value)},
            dropEvent: {type: Boolean, required: false, get: (value: boolean) => (value), set: (value: boolean) => (value)},
           
        },
            {    
                toJSON: { getters: true },
                toObject: { getters: true }
            }
        );

    }
}


const guildsSchemaInstance = new Guilds();

export const GuildModel: Model<IGuilds> = mongoose.models.Guilds || mongoose.model<IGuilds>("Guilds", guildsSchemaInstance);