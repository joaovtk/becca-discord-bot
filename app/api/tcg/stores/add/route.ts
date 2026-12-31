import { CreateStoreDto, ResponseStoresDto, StoreModel } from '@/model/stores';
import { dbConnect } from '@/lib/db';

export async function POST(request: Request) {
  await dbConnect();
  const body: CreateStoreDto = await request.json();
  const apikey = await request.json();
  if(apikey.apikey == process.env.APIKEY){
      try {
      if (body.storeId) {
        const existingStore = await StoreModel.findOne({
          storeId: body.storeId,
        });

        if (!existingStore) {
          const store = await StoreModel.create({
            storeId: body.storeId,
            storeType: body.storeType,
            limitedStore: body.limitedStore,
          });

          const payload: { message: string; data: ResponseStoresDto } = {
            message: 'store reference and letter created',
            data: store,
          };

          return new Response(JSON.stringify(payload), {
            status: 201,
            headers: { 'Content-Type': 'application/json' },
          });
        }

        return new Response(
          JSON.stringify({
            message: 'store already exists',
            data: existingStore,
          }),
          {
            status: 400,
            headers: { 'Content-Type': 'application/json' },
          }
        );
      }

      return new Response(
        JSON.stringify({
          message: 'missing params',
          data: [],
        }),
        {
          status: 400,
          headers: { 'Content-Type': 'application/json' },
        }
      );
    } catch (error) {
      console.error('POST /api/tcg error:', error);
      return new Response(
        JSON.stringify({
          message: 'Internal server error',
          data: [],
        }),
        {
          status: 500,
          headers: { 'Content-Type': 'application/json' },
        }
      );
    }
  }else {
    return new Response(
        JSON.stringify({
          message: 'Missing Api key or invalid',
          data: [],
        }),
        {
          status: 403,
          headers: { 'Content-Type': 'application/json' },
        }
      );
  }
}