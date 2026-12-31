import mongoose, { Model, mongo, Schema } from "mongoose";

export interface IStoreItems {
    readonly storeId: String,
    readonly itemId?: String,
}
export interface CreateStoreItemsDto extends Pick<IStoreItems, "storeId" | "itemId">{}
export interface StoreItemsResponseDto extends IStoreItems{}

export class StoreItems extends Schema<IStoreItems>{
    constructor(){
        super({
            storeId: {type: String, required: true, get: (value: String) => value, set: (value: String) => (value)},
            itemId: {type: String, required: true, get: (value: String) => value, set: (value: String) => (value)}
           
        },
            {    
                toJSON: { getters: true },
                toObject: { getters: true }
            }
        );

    }
}


const storeItemsSchemaInstance = new StoreItems();

export const StoreItemModel: Model<StoreItems> = mongoose.models.StoreItems || mongoose.model<IStoreItems>("StoreItems", storeItemsSchemaInstance);