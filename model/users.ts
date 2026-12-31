import mongoose, { Model, Schema } from 'mongoose';

export interface IUser {
    readonly userId: string;
    yen?: number;
    daily?: string;
}

export interface CreateUserDto extends Pick<IUser, 'userId'> {}
export interface UpdateUserDto extends Pick<IUser, 'userId' | 'daily' | 'yen'> {}
export interface UserResponseDto extends IUser {}

export class Users extends Schema<IUser> {
    constructor() {
        super(
            {
                userId: { type: String, required: true, unique: true },
                yen: { type: Number, required: false, default: 0 },
                daily: { type: String, required: false, default: '' },
            },
            {
                toJSON: { getters: true },
                toObject: { getters: true },
            }
        );
    }
}

const userSchemaInstance = new Users();
export const UserModel: Model<IUser> =
    mongoose.models.User || mongoose.model<IUser>('User', userSchemaInstance);