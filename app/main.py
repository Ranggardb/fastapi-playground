from fastapi import FastAPI
from app.routers import user_router
from app.routers import auth_router

app = FastAPI(title="FastAPI Async Playground")

app.include_router(auth_router.router)
app.include_router(user_router.router)

@app.get("/")
async def root():
    return {"message": "FastAPI Async Service + Repository Pattern is running"}
