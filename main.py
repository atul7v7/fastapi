from fastapi import FastAPI


from api.router import router

app: FastAPI = FastAPI()

app.include_router(router=router, prefix="/api")
