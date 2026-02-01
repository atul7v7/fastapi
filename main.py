from fastapi import FastAPI

from core.config import setting


from api.router import router

print("setting", setting.app_name)

app: FastAPI = FastAPI()

app.include_router(router=router, prefix="/api")
