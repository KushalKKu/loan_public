from fastapi import FastAPI
from app.api.chat import router as chat_router
from app.api.auth import router as auth_router
from app.db.models import init_db
from fastapi.middleware.cors import CORSMiddleware

init_db()

app = FastAPI(
    title="Chatbot API",
    description="Chatbot API with Authentication",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(chat_router)
