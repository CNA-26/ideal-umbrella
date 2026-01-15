import os
from fastapi import FastAPI
from dotenv import load_dotenv
load_dotenv()

app = FastAPI()

API_KEY = os.getenv("API_KEY")

@app.get("/")
def open_resource():
    return { "msg": "Hello!", "v": "0.1" }

@app.get("/protected")
def secret_resource(api_key: str = None):
    if not api_key or api_key != API_KEY:
        return { "msg": "Invalid key."}
    return { "msg": "I took 7 meatballs", "api_key": api_key }



