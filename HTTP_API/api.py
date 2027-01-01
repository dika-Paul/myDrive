#该模块用于构建 http 响应的接口

from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()

@app.get("/health", response_class=JSONResponse)
def health():
    return {
        "status": "ok"
    }