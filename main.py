from fastapi import FastAPI, Request
from fastapi.responses import Response
import httpx

app = FastAPI()

@app.post("/proxy")
async def proxy(request: Request):
    body = await request.body()
    target_url = request.query_params.get("url")
    if not target_url:
        return {"error": "缺少目标 url 参数"}
    # 将原请求的 headers、body、method 等转发
    async with httpx.AsyncClient() as client:
        proxied_resp = await client.request(
            method=request.method,
            url=target_url,
            headers={k: v for k, v in request.headers.items() if k != "host"},
            content=body
        )
        return Response(
            content=proxied_resp.content,
            status_code=proxied_resp.status_code,
            headers=dict(proxied_resp.headers),
            media_type=proxied_resp.headers.get("content-type")
        )