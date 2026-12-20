import csv
from team import Team

def load_matches(filename):
    matches = []
    with open(filename) as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            try:
                match = (row[0], int(row[1]), row[2], int(row[3]))
                matches.append(match)
            except (ValueError, IndexError):
                print(f"Skipping bad row: {row}")
    return matches


        
def build_table(matches):
    table = {}
    for home_team, home_goal, away_team, away_goal in matches:
        if home_team not in table:
            table[home_team] = Team(home_team)
        if away_team not in table:
            table[away_team] = Team(away_team)

        table[home_team].record(home_goal, away_goal)
        table[away_team].record(away_goal, home_goal)
    return table

def sort_key(pair):
    team, stats = pair
    goal_diff = stats.goal_diff()
    return (stats.pts, goal_diff, stats.gf)

matches = load_matches("matches.csv")
table = build_table(matches)
ranked = sorted(table.items(), key=sort_key, reverse=True)

for position, (team, stats) in enumerate(ranked, start=1):
    goal_diff = stats.goal_diff()
    print(f"{position}. {team} {stats.pts} pts, GD {goal_diff:+}")