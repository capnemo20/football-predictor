import pandas as pd
from math import exp, factorial


matches = pd.read_csv("data/E0.csv")
matches = matches.dropna(subset = ["FTHG", "FTAG"])
assert (matches["Div"] == "E0").all(), f"Expected division E0, got {matches['Div'].unique()}"
#League Averages
league_home_avg = matches["FTHG"].mean()
league_away_avg = matches["FTAG"].mean()

# print("League home avg:", round(league_home_avg, 2))
# print("League away avg:", round(league_away_avg, 2))

# <<<<<<<------------------------------------------------>>>>>>
#  HOME SCORED
# --- Version 1: spelled out (loops + dictionaries) ---

# home_goals={}
# home_games={}

# for index, row in matches.iterrows():
#     team = row["HomeTeam"]
#     if team not in home_goals:
#         home_goals[team] = 0
#         home_games[team] = 0
#     home_goals[team] = home_goals[team]+row["FTHG"]
#     home_games[team] = home_games[team]+1
    
# home_scored_avg_long = {}
# for team in home_goals:
#     home_scored_avg_long[team] = home_goals[team]/home_games[team]
    
    
# print("\nHome avg goals scored (loop): ")

# for team in sorted(home_scored_avg_long):
#     print(team, round(home_scored_avg_long[team],2))
    
    
# --- Shortcut: pandas groupby ---
home_scored_avg = matches.groupby("HomeTeam")["FTHG"].mean()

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

# <<<<<<<------------------------------------------------>>>>>>

# <<<<<<<------------------------------------------------>>>>>>
# Away goals scored
# --- Shortcut: pandas groupby ---
away_scored_avg = matches.groupby("AwayTeam")["FTAG"].mean()


# <<<<<<<------------------------------------------------>>>>>>
# Away goals conceded
away_conceded_avg = matches.groupby("AwayTeam")["FTHG"].mean()

# <<<<<<<------------------------------------------------>>>>>>

# <<<<<<<------------------------------------------------>>>>>>
# HOME ATTACKING STRENGTH
home_attack = matches.groupby("HomeTeam")["FTHG"].mean()/league_home_avg


# HOME DEFENSIVE STRENGTH
home_defence = matches.groupby("HomeTeam")["FTAG"].mean()/league_away_avg

# <<<<<<<------------------------------------------------>>>>>>
# <<<<<<<------------------------------------------------>>>>>>
# AWAY ATTACKING STRENGTH
away_attack = matches.groupby("AwayTeam")["FTAG"].mean()/league_away_avg



# AWAY DEFENSIVE STRENGTH
away_defence = matches.groupby("AwayTeam")["FTHG"].mean()/league_home_avg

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

    
    
    

# <<<<<<<------------------------------------------------>>>>>>
# <<<<<<<------------------------------------------------>>>>>>
# Chance of one exact score
# max_goals = 10
# home_win= 0 
# draw = 0
# away_win = 0
# best_prob = 0
# best_score = None

# for i in range(max_goals+1):
#     for j in range(max_goals+1):
#         score_prob = poisson_prob(i,home_xG)*poisson_prob(j,away_xG)
#         if i>j:
#             home_win+=score_prob
#         elif i<j:
#             away_win+=score_prob
#         else:
#             draw+=score_prob
            
#         if score_prob>best_prob:
#             best_prob = score_prob
#             best_score = (i,j)
# print(f"{home} Win: {home_win*100:.1f}%")
# print(f"{away} Win: {away_win*100:.1f}%")
# print(f"Draw: {draw*100:.1f}%")
# print(f"Most likely score: {home} {best_score[0]}-{best_score[1]} {away} Best Probability: {best_prob*100:.1f}%")
# print(f"Sum of percentage: {(home_win+draw+away_win)*100:.1f}%")




# <<<<<<<------------------------------------------------>>>>>>
# <<<<<<<------------------------------------------------>>>>>>
# Final Prediction

def predict(home_team,away_team):
    home_xG, away_xG = expected_goals(home_team,away_team)
    home_win= 0 
    draw = 0
    away_win = 0
    max_goals = 10
    best_prob = 0
    best_score = None
    
    for i in range(max_goals+1):
        for j in range(max_goals+1):
            score_prob = poisson_prob(i,home_xG)*poisson_prob(j,away_xG)
            if i>j:
                home_win+=score_prob
            elif i<j:
                away_win+=score_prob
            else:
                draw+=score_prob
            
            if score_prob>best_prob:
                best_prob = score_prob
                best_score = (i,j)
    return {
            "home_win":home_win,
            "away_win":away_win,
            "draw": draw,
            "most_likely_score": best_score,
            "most_likely_prob": best_prob,
            "home_xG":home_xG,
            "away_xG": away_xG
            
            
        }
        
        

# <<<<<<<------------------------------------------------>>>>>>
# <<<<<<<------------------------------------------------>>>>>>
# if __name__ == "__main__"

if __name__=="__main__":
    home = "Arsenal"
    away = "Chelsea"
    home_xG, away_xG = expected_goals(home, away)
    print("League home avg:", round(league_home_avg, 2))
    print("League away avg:", round(league_away_avg, 2))
    
    
    # home_conceded_goals={}
    # home_games={}
    # for index, row in matches.iterrows():
    #     team_home_for_conceded=row["HomeTeam"]
    #     if team_home_for_conceded not in home_conceded_goals:
    #         home_conceded_goals[team_home_for_conceded] = 0
    #         home_games[team_home_for_conceded] = 0
    #     home_conceded_goals[team_home_for_conceded] = home_conceded_goals[team_home_for_conceded]+row["FTAG"]
    #     home_games[team_home_for_conceded] = home_games[team_home_for_conceded]+1

    print("\nHome goals conceded (groupby):")
    print(home_conceded_avg.round(2))
    print("\nAway goals scored (groupby): ")
    print(away_scored_avg.round(2))
    print("\nHome goals scored (groupby):")
    print(home_scored_avg.round(2))
    print("\nAway goals conceded (groupby): ")
    print(away_conceded_avg.round(2))
    print("\nHome attacking strength (groupby): ")
    print(home_attack.round(2))
    print("\nHome defensive strength (groupby): ")
    print(home_defence.round(2))
    print("\nAway attacking strength (groupby): ")
    print(away_attack.round(2))
    print("\nAway defensive strength (groupby): ")
    print(away_defence.round(2))
    print(f"{home} Home xG: {home_xG:.2f}")
    print(f"{away} Away xG: {away_xG:.2f}")
    k=5
    prob_k_goals = poisson_prob(k, home_xG)
    print(f"The chance of {home} scoring {k} goals against {away} is: {prob_k_goals*100:.1f}%")

    for goal in range(k+1):
        prob = poisson_prob(goal, home_xG)
        print(f"{home} {goal} goal probability is {prob*100:.1f}%") 
    home_team = "Arsenal"
    away_team = "Chelsea"    
    final_prediction = predict(home_team, away_team)
    score = final_prediction["most_likely_score"]
    print(
        f"{home_team} Win: {final_prediction['home_win']*100:.1f}% "
        f"\nDraw: {final_prediction['draw']*100:.1f}% "
        f"\n{away_team} Win: {final_prediction['away_win']*100:.1f}% "
        f"\nMost likely: {score[0]}-{score[1]} ({final_prediction['most_likely_prob']*100:.1f}%) "
        f"\nHome xG: {final_prediction['home_xG']:.2f} "
        f"\nAway xG: {final_prediction['away_xG']:.2f}"
    )
    home_team = "Man City"
    away_team = "Liverpool"    
    final_prediction = predict(home_team, away_team)
    score = final_prediction["most_likely_score"]
    print(
        f"{home_team} Win: {final_prediction['home_win']*100:.1f}% "
        f"\nDraw: {final_prediction['draw']*100:.1f}% "
        f"\n{away_team} Win: {final_prediction['away_win']*100:.1f}% "
        f"\nMost likely: {score[0]}-{score[1]} ({final_prediction['most_likely_prob']*100:.1f}%) "
        f"\nHome xG: {final_prediction['home_xG']:.2f} "
        f"\nAway xG: {final_prediction['away_xG']:.2f}"
    )
    


# <<<<<<<------------------------------------------------>>>>>>
