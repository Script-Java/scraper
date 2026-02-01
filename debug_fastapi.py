from fastapi import FastAPI
import uvicorn
import os

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

if __name__ == "__main__":
    print("Starting minimal uvicorn...")
    uvicorn.run(app, host="127.0.0.1", port=9001)
