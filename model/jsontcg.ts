export interface ITcgAbility {
  type: string;
  name: string;
  effect: string;
}

export interface ITcgAttack {
  name: string;
  cost: string[];
  damage: string | null;
  effect: string | null;
}

export interface ITcgWeaknessOrResistance {
  type: string;
  value: string;
}

export interface ITcgSet {
  id: string;
  name: string;
}

export interface IJson {
  id: string;
  localId: string;
  name: string;
  rarity: string;
  category: string;
  types: string[];
  hp: number;
  stage: string;
  abilities: ITcgAbility[];
  attacks: ITcgAttack[];
  weaknesses: ITcgWeaknessOrResistance[];
  resistances: ITcgWeaknessOrResistance[];
  retreat: number;
  illustrator: string;
  set: ITcgSet;
}

export type TcgCardList = IJson[];