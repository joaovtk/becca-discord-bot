import { TcgModel, TcgResponseDto } from "@/model/tcg";
import { dbConnect } from "@/lib/db";

export async function POST(request: Request) {
  try {
    await dbConnect();
    const body: TcgResponseDto = await request.json();

    if (body.cardId && body.userId) {
      const record = await TcgModel.findOne({
        cardId: body.cardId,
        userId: body.userId,
      });

      if (!record) {
        return new Response(
          JSON.stringify({ message: "User does not exist", data: [] }),
          {
            status: 403,
            headers: { "Content-Type": "application/json" },
          }
        );
      }

      return new Response(
        JSON.stringify({ message: "Returning information", data: record }),
        {
          status: 200,
          headers: { "Content-Type": "application/json" },
        }
      );
    }

    return new Response(
      JSON.stringify({ message: "Missing params", data: [] }),
      {
        status: 400,
        headers: { "Content-Type": "application/json" },
      }
    );
  } catch (error) {
    console.error("POST /api/tcg/detail error:", error);
    return new Response(
      JSON.stringify({ message: "Internal server error", data: [] }),
      {
        status: 500,
        headers: { "Content-Type": "application/json" },
      }
    );
  }
}