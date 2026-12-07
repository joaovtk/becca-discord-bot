import mongoose, { Model, mongo, Schema } from "mongoose";

export interface IUser {
    readonly userId: String,
    yen?: number,
    daily?: String 
}

export interface CreateUserDto extends Pick<IUser, "userId">{}
export interface UpdatUserDto extends Pick<IUser, "userId" | "daily" | "yen">{}
export interface UserResponseDto extends IUser{}

export class Users extends Schema<IUser>{
    constructor(){
        super({
            userId: {type: String, required: true, get: (value: String) => value, set: (value: String) => (value)},
            yen: {type: Number, required: false, get: (value: number) => Number((value.toFixed(1))), set: (value: number) => Number((value.toFixed(1)))},
            daily: {type: String, required: false, get: (value: String) => value, set: (value: String) => (value)}
        },
            {    
                toJSON: { getters: true },
                toObject: { getters: true }
            }
    
        );
    }

}

const userSchemaInstance = new Users();

export const UserModel: Model<IUser> = mongoose.models.User || mongoose.model<IUser>("User", userSchemaInstance);