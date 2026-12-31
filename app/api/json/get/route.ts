import { IJson } from "@/model/jsontcg";
import { findCardById } from "@/lib/tcg-json-search";

export async function POST(request: Request) {
  try {
    const body: Partial<IJson> = await request.json();

    if (!body.id) {
      return new Response(
        JSON.stringify({ message: "id is missing", data: null }),
        {
          status: 400,
          headers: { "Content-Type": "application/json" },
        }
      );
    }

    const card = await findCardById(body.id);

    if (!card) {
      return new Response(
        JSON.stringify({ message: "card not found", data: null }),
        {
          status: 404,
          headers: { "Content-Type": "application/json" },
        }
      );
    }

    return new Response(
      JSON.stringify({ message: "card found", data: card }),
      {
        status: 200,
        headers: { "Content-Type": "application/json" },
      }
    );
  } catch (error) {
    console.error("POST /api/tcg/json error:", error);
    return new Response(
      JSON.stringify({ message: "internal server error", data: null }),
      {
        status: 500,
        headers: { "Content-Type": "application/json" },
      }
    );
  }
}