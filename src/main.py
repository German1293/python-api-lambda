from fastapi import FastAPI
from ai_routes import router as ai_api_router
from mangum import Mangum

app = FastAPI()
# add commit 1045
@app.get("/")
def root():
    return {"message": "FastAPI up"}
@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(ai_api_router, prefix="/api/v1/ai")

handler = Mangum(app)


