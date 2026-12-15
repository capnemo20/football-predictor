import pandas as pd
from math import exp, factorial,pow


matches = pd.read_csv("data/E0.csv")
matches = matches.dropna(subset = ["FTHG", "FTAG"])
assert (matches["Div"] == "E0").all(), f"Expected division E0, got {matches['Div'].unique()}"
#League Averages
league_home_avg = matches["FTHG"].mean()
league_away_avg = matches["FTAG"].mean()

print("League home avg:", round(league_home_avg, 2))
print("League away avg:", round(league_away_avg, 2))

# <<<<<<<------------------------------------------------>>>>>>
#  HOME SCORED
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
    
    
# print("\nHome avg goals scored (loop): ")

# for team in sorted(home_scored_avg_long):
#     print(team, round(home_scored_avg_long[team],2))
    
    
# --- Shortcut: pandas groupby ---
home_scored_avg = matches.groupby("HomeTeam")["FTHG"].mean()
print("\nHome goals scored (groupby):")
print(home_scored_avg.round(2))
# <<<<<<<------------------------------------------------>>>>>>

# <<<<<<<------------------------------------------------>>>>>>
#Home goals conceded
# --- Version 1: spelled out (loops + dictionaries) ---

# home_conceded_goals={}
# home_games={}
# for index, row in matches.iterrows():
#     team_home_for_conceded=row["HomeTeam"]
#     if team_home_for_conceded not in home_conceded_goals:
#         home_conceded_goals[team_home_for_conceded] = 0
#         home_games[team_home_for_conceded] = 0
#     home_conceded_goals[team_home_for_conceded] = home_conceded_goals[team_home_for_conceded]+row["FTAG"]
#     home_games[team_home_for_conceded] = home_games[team_home_for_conceded]+1
    
    
# home_conceded_avg_long = {}
# for team in home_conceded_goals:
#     home_conceded_avg_long[team] = home_conceded_goals[team]/home_games[team]
    

# print("\nHome avg goals conceded (loop): ")
# for team in sorted(home_conceded_avg_long):
#     print(team, round(home_conceded_avg_long[team],2))
    

# --- Shortcut: pandas groupby ---
home_conceded_avg=  matches.groupby("HomeTeam")["FTAG"].mean()
print("\nHome goals conceded (groupby):")
print(home_conceded_avg.round(2))
# <<<<<<<------------------------------------------------>>>>>>

# <<<<<<<------------------------------------------------>>>>>>
# Away goals scored
# --- Shortcut: pandas groupby ---
away_scored_avg = matches.groupby("AwayTeam")["FTAG"].mean()
print("\nAway goals scored (groupby): ")
print(away_scored_avg.round(2))

# <<<<<<<------------------------------------------------>>>>>>
# Away goals conceded
away_conceded_avg = matches.groupby("AwayTeam")["FTHG"].mean()
print("\nAway goals conceded (groupby): ")
print(away_conceded_avg.round(2))
# <<<<<<<------------------------------------------------>>>>>>

# <<<<<<<------------------------------------------------>>>>>>
# HOME ATTACKING STRENGTH
home_attack = matches.groupby("HomeTeam")["FTHG"].mean()/league_home_avg
print("\nHome attacking strength (groupby): ")
print(home_attack.round(2))

# HOME DEFENSIVE STRENGTH
home_defence = matches.groupby("HomeTeam")["FTAG"].mean()/league_away_avg
print("\nHome defensive strength (groupby): ")
print(home_defence.round(2))
# <<<<<<<------------------------------------------------>>>>>>
# <<<<<<<------------------------------------------------>>>>>>
# AWAY ATTACKING STRENGTH
away_attack = matches.groupby("AwayTeam")["FTAG"].mean()/league_away_avg
print("\nAway attacking strength (groupby): ")
print(away_attack.round(2))



# AWAY DEFENSIVE STRENGTH
away_defence = matches.groupby("AwayTeam")["FTHG"].mean()/league_home_avg
print("\nAway defensive strength (groupby): ")
print(away_defence.round(2))
# <<<<<<<------------------------------------------------>>>>>>

# <<<<<<<------------------------------------------------>>>>>>
# NOW GOING TO ADD THE FUNCTIONALITY TO CALCULATE EXPECTED GOALS FOR A GIVEN MATCH
                        #   || ||
                            # V

def expected_goals(home_team, away_team):
    h_attack = home_attack[home_team]
    h_defence = home_defence[home_team]
    a_attack = away_attack[away_team]
    a_defence = away_defence[away_team]
    
    home_xG = h_attack * a_defence * league_home_avg
    away_xG = a_attack * h_defence * league_away_avg
    
    return home_xG, away_xG

home = "Arsenal"
away = "Chelsea"
home_xG, away_xG = expected_goals(home, away)
print(f"{home} Home xG: {home_xG:.2f}")
print(f"{away} Away xG: {away_xG:.2f}")


# # shorter version of the function
# def expected_goals(home_team, away_team):
#     home_xG = home_attack[home_team] * away_defence[away_team] * league_home_avg
#     away_xG = away_attack[away_team] * home_defence[home_team] * league_away_avg
    
#     return home_xG, away_xG




# <<<<<<<------------------------------------------------>>>>>>
# <<<<<<<------------------------------------------------>>>>>>
# POISSON MATHS FOR EXACT SCORE

# returns probability of k number of goals in a single match against xG
def poisson_prob(k, xg):
    return ((xg**k)*exp(-xg))/factorial(k)

k=2
prob_k_goals = poisson_prob(k, home_xG)
print(f"The chance of {home} scoring {k} goals against {away} is: {prob_k_goals*100:.1f}%")

for goal in range(6):
    prob = poisson_prob(goal, home_xG)
    print(f"{home} {goal} goal probability is {prob*100:.1f}%")     
    
    
    
    











# <<<<<<<------------------------------------------------>>>>>>