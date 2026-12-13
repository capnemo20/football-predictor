import pandas as pd

matches = pd.read_csv("data/E0.csv")
matches = matches.dropna(subset = ["FTHG", "FTAG"])

#League Averages
league_home_avg = matches["FTHG"].mean()
league_away_avg = matches["FTAG"].mean()

print("League home avg:", round(league_home_avg, 2))
print("League away avg:", round(league_away_avg, 2))



# --- Version 1: spelled out (loops + dictionaries) ---

home_goals={}
home_games={}

for index, row in matches.iterrows():
    team = row["HomeTeam"]
    if team not in home_goals:
        home_goals[team] = 0
        home_games[team] = 0
    home_goals[team] = home_goals[team]+row["FTHG"]
    home_games[team] = home_games[team]+1
    
home_scored_avg_long = {}
for team in home_goals:
    home_scored_avg_long[team] = home_goals[team]/home_games[team]
    
    
print("\nHome goals scored (loop): ")

for team in sorted(home_scored_avg_long):
    print(team, round(home_scored_avg_long[team],2))
    
    
# --- Shortcut: pandas groupby ---
# home_scored_avg = matches.groupby("HomeTeam")["FTHG"].mean()
# print("\nHome goals scored (groupby):")
# print(home_scored_avg.round(2))