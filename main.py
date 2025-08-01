from fastapi import FastAPI, Request
import json

app = FastAPI()

@app.post("/")
@app.get("/")
@app.put("/")
@app.delete("/")
@app.patch("/")
async def print_request_info(request: Request):
    # Print headers
    print("=== REQUEST HEADERS ===")
    for name, value in request.headers.items():
        print(f"{name}: {value}")
    
    # Print body
    print("\n=== REQUEST BODY ===")
    try:
        body = await request.body()
        if body:
            # Try to decode as JSON for pretty printing
            try:
                json_body = json.loads(body.decode())
                print(json.dumps(json_body, indent=2))
            except (json.JSONDecodeError, UnicodeDecodeError):
                # If not JSON or can't decode, print raw
                print(body.decode('utf-8', errors='replace'))
        else:
            print("(empty body)")
    except Exception as e:
        print(f"Error reading body: {e}")
    
    print("=" * 30)
    
    return {"message": "Request headers and body printed to console"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)