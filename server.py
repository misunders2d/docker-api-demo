from fastapi import FastAPI
import os

app = FastAPI()

@app.get("/{text}")
def read_item(text: str):
    # Just echo back who sent it (host) and what they said
    return {
        "server_says": f"I received: {text}",
        "processed_by": os.getenv("HOSTNAME", "unknown-container")
    }