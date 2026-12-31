import fs from 'node:fs/promises';
import path from 'node:path';
import type { IJson } from '@/model/jsontcg';

const JSON_DIR = path.join(process.cwd(), 'data', 'json');

type CardIndex = Map<string, IJson>;

let cardIndexCache: CardIndex | null = null;
let indexPromise: Promise<CardIndex> | null = null;

async function buildCardIndex(): Promise<CardIndex> {
  const index: CardIndex = new Map();
  const entries = await fs.readdir(JSON_DIR, { withFileTypes: true });

  const jsonFiles = entries
    .filter((entry) => entry.isFile() && entry.name.toLowerCase().endsWith('.json'))
    .map((entry) => entry.name);

  await Promise.all(
    jsonFiles.map(async (fileName) => {
      const filePath = path.join(JSON_DIR, fileName);

      try {
        const raw = await fs.readFile(filePath, 'utf-8');
        const parsed: unknown = JSON.parse(raw);

        const cards = Array.isArray(parsed)
          ? parsed
          : Array.isArray((parsed as { cards?: unknown })?.cards)
            ? (parsed as { cards: unknown[] }).cards
            : [];

        for (const item of cards) {
          const card = item as IJson;
          if (card?.id && !index.has(card.id)) {
            index.set(card.id, card);
          }
        }
      } catch (err) {
        console.error(`[TCG JSON] Falha ao ler ${fileName}:`, err);
      }
    })
  );

  cardIndexCache = index;
  return index;
}

export async function getCardIndex(): Promise<CardIndex> {
  if (cardIndexCache) return cardIndexCache;

  if (!indexPromise) {
    indexPromise = buildCardIndex().finally(() => {
      indexPromise = null;
    });
  }

  return indexPromise;
}

export async function findCardById(cardId: string): Promise<IJson | null> {
  const index = await getCardIndex();
  return index.get(cardId.trim()) ?? null;
}

export function clearCardIndexCache(): void {
  cardIndexCache = null;
}