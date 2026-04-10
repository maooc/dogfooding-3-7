from fastapi import FastAPI
from database import engine
from models.user import Base
from routers import users

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="用户管理 API",
    description="用户注册、登录、信息管理后端服务",
    version="1.0.0"
)

app.include_router(users.router)


@app.get("/")
def root():
    return {"message": "用户管理 API 服务已启动", "docs": "/docs"}
