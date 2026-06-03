#!/usr/bin/env python3
from fastapi import FastAPI
app=FastAPI()
tools=[]

@app.get("/tools")
def list_tools():
    return {"tools":tools}

@app.post("/tools/register")
def register(tool:dict):
    tools.append(tool)
    return {"status":"ok"}

@app.post("/tools/call")
def call(req:dict):
    for t in tools:
        if t["name"]==req.get("name"):
            return {"result":f"Called {req['name']}"}
    return {"error":"Not found"}

@app.get("/health")
def health():
    return {"status":"ok","tools":len(tools)}

if __name__=="__main__":
    import uvicorn
    uvicorn.run(app,host="0.0.0.0",port=8000)
