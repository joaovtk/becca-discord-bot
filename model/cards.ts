import mongoose, { Model, mongo, Schema } from "mongoose";

export interface ICards {
    readonly userId: String,
    readonly cardId: String,
    cardName?: String 
    imageUrl?: String 
}

export interface CreateCardsDto extends Pick<ICards, "userId" | "cardId" | "imageUrl" | "cardName">{}
export interface UpdateCardsDto extends Pick<ICards, "cardName" | "imageUrl" | "userId" | "cardId">{}
export interface CardsResponseDto extends ICards{}

export class Cards extends Schema<ICards>{
    constructor(){
        super({
            userId: {type: String, required: true, get: (value: String) => value, set: (value: String) => (value)},
            cardId: {type: String, required: true, get: (value: String) => value, set: (value: String) => (value)},
            cardName: {type: String, required: false, get: (value: String) => value, set: (value: String) => (value)},
            imageUrl: {type: String, required: false, get: (value: String) => value, set: (value: String) => (value)},
           
        },
            {    
                toJSON: { getters: true },
                toObject: { getters: true }
            }
        );

    }
}


const cardsSchemaInstance = new Cards();
export const CardModel: Model<ICards> = mongoose.models.Cards || mongoose.model<ICards>("Cards", cardsSchemaInstance);