export async function POST(request: Request){
    return new Response(JSON.stringify({"Messsage": "test page"}), {
        status: 200,
        headers: { 'Content-Type': 'application/json' }
    });
}

