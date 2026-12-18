import pandas as pd

print("1. Pandas Series - 1D Data")
scores = [98500, 87000, 92000, 88000, 96000]
players = pd.Series(scores, index=["Nightwolf", "StarBlaze", "PixelKing", "CyberFox", "IronStorm"])
print(players)

print()

print("2. Pandas DataFrame - 2D Data")
data = {
    "Player": ["Nightwolf", "StarBlaze", "PixelKing", "CyberFox", "IronStorm"],
    "Level": [42, 52, 35, 30, 27],
    "Score": [98500, 87000, 92000, 88000, 96000],
    "Wins": [210, 185, 162, 140, 118]
}
df = pd.DataFrame(data)
print(df)

print()

print("3. Accessing Rows")
print("Row 0 [Top Player]:")
print(df.loc[0])
print("Row 2 and 3")
print(df.loc[2:3])

print()

df.to_csv("Leaderboard.csv", index=False)

print("4. Reading a CSV File")
full_df = pd.read_csv("Leaderboard.csv")
print("First 5 rows:")
print(full_df.head())
print("Last 3 rows:")
print(full_df.tail(3))
print("Dataset Info:")
print(full_df.info())

print()

print("5. Filtering Data")
print("Rows with missing values will be dropped")
clean_df = full_df.dropna()
print(clean_df.to_string())
print("Missing values will be filled with 0")
filled_df = full_df.fillna(0)
print(filled_df.to_string())