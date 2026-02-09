from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from database import menu_collection

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve frontend files
app.mount("/frontend", StaticFiles(directory="../frontend"), name="frontend")


@app.get("/", response_class=HTMLResponse)
def home():
    with open("../frontend/index.html", "r", encoding="utf-8") as f:
        return f.read()


@app.get("/menu")
def get_menu():
    return list(menu_collection.find({}, {"_id": 0}))


@app.post("/bill")
def generate_bill(data: dict):
    return {
        "message": "Bill generated successfully",
        "total": data.get("total", 0)
    }
