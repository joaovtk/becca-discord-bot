import mongoose, { Model, Schema } from 'mongoose';
import { stringifyResumeDataCache } from 'next/dist/server/resume-data-cache/resume-data-cache';

export interface ITcg {
    readonly cardId: String;
    userId: String;
    readonly rarity: String;
}
export interface transfer {
    readonly cardId: String;
    userId: String;
    userTargetId: String;
}
export interface CreateTcgDto extends Pick<ITcg, 'userId' | 'cardId' | "rarity"> {}
export interface UpdateTcgDto extends Pick<transfer, 'userId' | 'cardId' | 'userTargetId'> {}
export interface TcgResponseDto extends ITcg {}

export class Tcg extends Schema<ITcg> {
    constructor(){
        super(
            {
                cardId: {type: String, required: true, unique: false},
                userId: {type: String, required: true, unique: false},
                rarity: {type: String, required: false, unique: false}
            },
            {
                toJSON: { getters: true },
                toObject: { getters: true },
            }
        )
    }
}

const tcgSchemaInstace = new Tcg();
export const TcgModel: Model<ITcg> = mongoose.models.Tcg || mongoose.model<ITcg>("Tcg", tcgSchemaInstace);

