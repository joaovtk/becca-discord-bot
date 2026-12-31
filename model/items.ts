import mongoose, { Model, mongo, Schema } from "mongoose";

export enum EnumItems {
    BoosterPack="BoosterPack",
    ExclusiveCard="ExclusiveCard",
    BattleItems="BattleItems"
}

export interface IItems {
    readonly itemId: String,
    itemName: String
    typeItem?: EnumItems,
    exclusiveItem?: boolean 
}
export interface CreateItemsDto extends Pick<IItems, "itemId" | "itemName" | "typeItem" | "exclusiveItem">{}
export interface UpdateItemsDto extends Pick<IItems, "itemId" | "itemName" | "typeItem" | "exclusiveItem">{}
export interface ItemsResponseDto extends IItems{}

export class Items extends Schema<IItems>{
    constructor(){
        super({
            itemId: {type: String, required: true, get: (value: String) => value, set: (value: String) => (value)},
            itemName: {type: String, required: false, get: (value: String) => value, set: (value: String) => (value)},
            exclusiveItem: {type: Boolean, required: false, get: (value: boolean) => (value), set: (value: boolean) => (value)},
            typeItem: {type: EnumItems, required: false, get: (value: EnumItems) => value, set: (value: EnumItems) => (value)}
           
        },
            {    
                toJSON: { getters: true },
                toObject: { getters: true }
            }
        );

    }
}


const itemsSchemaInstance = new Items();

export const ItemsModel: Model<IItems> = mongoose.models.Items || mongoose.model<IItems>("Items", itemsSchemaInstance);