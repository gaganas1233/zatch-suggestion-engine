from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from suggest import get_suggestions

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Suggestion API running 🚀"}

@app.get("/suggest")
def suggest(query: str):
    return {
        "success": True,
        "suggestions": get_suggestions(query)
    }