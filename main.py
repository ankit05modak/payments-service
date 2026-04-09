from fastapi import FastAPI
from api.payment import payment_router


app = FastAPI()
app.include_router(payment_router)

@app.get("/")
async def health_check():
    return {"status": "ok"}