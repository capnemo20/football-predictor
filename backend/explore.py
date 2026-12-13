import pandas as pd
matches = pd.read_csv("data/E0.csv")

# print(matches.shape)
# print(matches.head())
# print(matches.columns)
# print(matches["HomeTeam"].head())

# counts = matches["FTR"].value_counts()
# home_wins = counts["H"]
# total = len(matches)
# percent = round(home_wins/total*100,2)
# print("Always home accuracy: ",percent)
print(round(matches["FTR"].value_counts(normalize=True)*100, 2))