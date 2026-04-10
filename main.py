from fastapi import FastAPI
from app.database import engine, Base
from app.api.users import router as users_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="用户管理 API 服务",
    description="用户注册、登录、信息查询、更新和删除的后端 API 服务",
    version="1.0.0",
)

app.include_router(users_router)


@app.get("/")
def root():
    return {"message": "用户管理 API 服务运行正常", "docs": "/docs"}
