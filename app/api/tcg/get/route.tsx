import { TcgModel, TcgResponseDto } from "@/model/tcg";

export async function POST(request: Request){
    try {
       const body: TcgResponseDto = await request.json();
       
       if(body.cardId && body.userId){
            const query = await TcgModel.findOne({cardId: body.cardId, $and: [{
                userId: body.userId
            }]});
            if(!query){
                 return new Response(JSON.stringify({"Message": "User does not exist", status: 403, data: []}));  
            }else {
                return new Response(JSON.stringify({"Message": "Returning information", status: 200, data: query}));
            } 
       }else {
            return new Response(JSON.stringify({"Message": "Missing params", status: 400, data: []}));
       }
    }catch {
        return new Response(JSON.stringify({"Message": "Internal server error", status: 500, data: []}));
    }
}