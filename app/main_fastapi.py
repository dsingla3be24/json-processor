from fastapi import FastAPI
from pydantic import BaseModel, RootModel
from typing import Any, Dict
from .processor import process_data

app = FastAPI()

class Payload(RootModel[Dict[str, Any]]):
    pass

@app.post('/process')
async def process_endpoint(payload: Payload):
    result = process_data(payload.root)
    return result
