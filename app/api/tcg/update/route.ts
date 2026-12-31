import { TcgModel, UpdateTcgDto } from "@/model/tcg";
import { dbConnect } from "@/lib/db";

export async function POST(request: Request) {
  try {
    await dbConnect();
    const body: UpdateTcgDto = await request.json();

    if (body.userId && body.cardId) {
      if (!body.userTargetId) {
        return new Response(
          JSON.stringify({ message: "Missing UserTargetId", data: [] }),
          {
            status: 400,
            headers: { "Content-Type": "application/json" },
          }
        );
      }

      const existingRecord = await TcgModel.findOne({
        cardId: body.cardId,
        userId: body.userId,
      });

      if (!existingRecord) {
        return new Response(
          JSON.stringify({ message: "Record not found", data: [] }),
          {
            status: 404,
            headers: { "Content-Type": "application/json" },
          }
        );
      }

      const updatedRecord = await TcgModel.findOneAndUpdate(
        { cardId: body.cardId, userId: body.userId },
        { $set: { userId: body.userTargetId } },
        { new: true }
      );

      return new Response(
        JSON.stringify({ message: "Record updated", data: updatedRecord }),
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
    console.error("POST /api/tcg/update error:", error);
    return new Response(
      JSON.stringify({ message: "Internal server error", data: [] }),
      {
        status: 500,
        headers: { "Content-Type": "application/json" },
      }
    );
  }
}