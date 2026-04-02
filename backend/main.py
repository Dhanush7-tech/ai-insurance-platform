from fastapi import FastAPI

from routes.user import router as user_router
from routes.payout import router as payout_router
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/")
def home():
    return {"message": "AI Insurance Backend Running 🚀"}

# include routers
app.include_router(user_router)
app.include_router(payout_router)