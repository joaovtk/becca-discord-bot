import mongoose, { Model, mongo, Schema } from "mongoose";


export interface IStore {
    readonly storeId: String,
    storeType?: String,
    limitedStore?: boolean,
}
export interface CreateStoreDto extends Pick<IStore, "storeId" | "storeType" | "limitedStore">{}
export interface UpdateStoresDto extends Pick<IStore, "storeId" | "storeType" | "limitedStore">{}
export interface ResponseStoresDto extends IStore{}

export class Stores extends Schema<IStore>{
    constructor(){
        super({
            storeId: {type: String, required: true, get: (value: String) => value, set: (value: String) => (value)},
            storeType: {type: String, required: true, get: (value: String) => value, set: (value: String) => (value)},
            limitedStore: {type: Boolean, required: true, get: (value: boolean) => (value), set: (value: boolean) => (value)},
           
        },
            {    
                toJSON: { getters: true },
                toObject: { getters: true }
            }
        );

    }
}


const storesSchemaInstance = new Stores();

export const StoreModel: Model<IStore> = mongoose.models.Stores || mongoose.model<IStore>("Stores", storesSchemaInstance);