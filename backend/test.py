# arsenal_home_attack = 1.28
# arsenal_home_defence = .56
# chelsea_away_attack = 1.11
# chelsea_away_defence = 1.17

def expected_goals(home_team, away_team):
    h_attack = home_attack[home_team]
    h_defence = home_defence[home_team]
    a_attack = away_attack[away_team]
    a_defence = away_defence[away_team]
    
    Home_xG = round(h_attack * a_defence * league_home_avg, 2)
    Away_xG = round(a_attack * h_defence * league_away_avg, 2)
    
    return Home_xG, Away_xG


home_xG, away_xG = expected_goals("Arsenal", "Chelsea")
print(f"Arsenal Home xG: {home_xG}")
print(f"Chelsea Away xG: {away_xG}")
