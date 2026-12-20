import csv
from pathlib import Path

BASE_DIR = Path(__file__).parent

def load_goals(file_path):
    goals = []
    with open(file_path) as file:
        reader = csv.reader(file)
        next(reader)  # skip header row
        for row in reader:
            try:
                goals.append((row[0], int(row[2])))
            except (ValueError, IndexError):
                print(f"Skipping invalid row: {row}")
    return goals


def build_league_table(goals):
    league_table = {}
    for player, goal in goals:
        if player in league_table:
            league_table[player] += goal
        else:
            league_table[player] = goal
    return league_table


goals = load_goals(BASE_DIR / "player.csv")
league_table = build_league_table(goals)


for player, total in sorted(league_table.items(), key=lambda x: x[1], reverse=True):
    print(f"{player}: {total}")
