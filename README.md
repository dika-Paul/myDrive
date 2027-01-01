# 开发日志

## v 0.1 基础 http api 构建

​	成功构建了基础的单个 http api，并测试了对应访问的返回结果

```python
from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()

@app.get("/health", response_class=JSONResponse)
def health():
    return {
        "status": "ok"
    }
```

### 	三个最小测试

​	**h1：** 对 /health 的访问

![image-20270101152305356](版本测试结果附件\v 0.1\image-20270101152305356.png)

​	**h2：** 对 /undefined 的访问

![image-20270101152221115](版本测试结果附件\v 0.1\image-20270101152221115.png)

​	**h3：** 重启后的访问

![image-20270101152352794](版本测试结果附件\v 0.1\image-20270101152352794.png)

​	服务启动完整记录

```
(.venv) PS E:\pythonProjects\myDrive> uv run python -m uvicorn HTTP_API.api:app 
INFO:     Started server process [66468]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     127.0.0.1:53375 - "GET /health HTTP/1.1" 200 OK
INFO:     127.0.0.1:64193 - "GET /undefined HTTP/1.1" 404 Not Found
INFO:     Shutting down
INFO:     Waiting for application shutdown.
INFO:     Application shutdown complete.
INFO:     Finished server process [66468]

(.venv) PS E:\pythonProjects\myDrive> uv run python -m uvicorn HTTP_API.api:app
INFO:     Started server process [81204]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     127.0.0.1:64295 - "GET /health HTTP/1.1" 200 OK
INFO:     127.0.0.1:64305 - "GET /undefined HTTP/1.1" 404 Not Found
INFO:     Shutting down
INFO:     Waiting for application shutdown.
INFO:     Application shutdown complete.
INFO:     Finished server process [81204]
```