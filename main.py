from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from user_api.database import engine, Base
from user_api.routers import users

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="用户管理 API",
    description="提供用户注册、登录、信息管理等功能的 RESTful API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router)


@app.get("/")
def root():
    return {
        "message": "用户管理 API 服务运行中",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
