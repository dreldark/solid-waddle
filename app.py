import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI

app = FastAPI()

class Req(BaseModel):
    text: str

@app.post("/process")
async def process(req: Req):
    key = os.getenv("ABLITERATION_API_KEY")
    if not key:
        raise HTTPException(500, "no key")
    c = OpenAI(base_url="https://api.abliteration.ai/v1", api_key=key)
    r = c.chat.completions.create(model="abliterated-model",
          messages=[{"role":"user","content":req.text}])
    return {"result": r.choices[0].message.content}

@app.post("/pipeline")
async def pipeline(req: Req):
    return await process(req)# test Sat Nov 28 14:20:20 CUT 2026
