from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from poisson import predict, home_attack, away_attack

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
    # if home not in home_attack:
    #     raise HTTPException(status_code=404, detail= f"Sorry,{home} not Found")
    # elif away not in away_attack:
        
    #     raise HTTPException(status_code=404, detail= f"Sorry,{away} not Found")
        
    try:
        return predict(home,away)
    except KeyError as error:
        missing_team = error.args[0]
        raise HTTPException(status_code=404, detail= f"Sorry,{missing_team} not Found")
    
        
    
