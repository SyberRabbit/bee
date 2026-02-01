from fastapi import FastAPI
from app.api import encrypt

app = FastAPI()

# 路由挂载
app.include_router(encrypt.router, prefix="/api")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
