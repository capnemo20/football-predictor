from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from poisson import predict

app = FastAPI()

# Allow the React dev server (Vite, port 5173) to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "Football Predictor API is running"}


# --- Version 1: spelled out ---
@app.get("/api/teams")
def get_teams():
    teams = []
    teams.append("Arsenal")
    teams.append("Chelsea")
    teams.append("Liverpool")
    teams.append("Man City")
    result = {"teams": teams}
    return result

# --- Version 2: shortcut (same result) ---
# @app.get("/api/teams")
# def get_teams():
#     return {"teams": ["Arsenal","Chelsea", "Liverpool", "Man City"]}


# <<<<--------------Query Parameters---------------->>>>
@app.get("/api/predict")
def get_prediction(home:str, away:str):
    return predict(home,away)
    
