def points_for(goals_for, goals_against):    # CHANGED: clearer names
    if goals_for > goals_against:
        return 3
    elif goals_for < goals_against:
        return 0                             # CHANGED: a loss is 0, not 3
    else:
        return 1

matches= [('man utd', 1, 'spurs', 2), ('chelsea', 2, 'arsenal', 2), ('chelsea', 3, 'spurs', 0)]


def build_table(matches):
    points = {}
    for home_team , home_goal, away_team , away_goal in matches:
        if home_team not in points:
            points[home_team] = 0
        if away_team not in points:
            points[away_team] = 0
        points[home_team] += points_for(home_goal, away_goal)
        points[away_team] += points_for(away_goal, home_goal) 
    return points
    
table = build_table(matches)   

def get_points(pair):
    return pair[1]

ranked = sorted(table.items(), key=get_points, reverse=True)

for position, (team, points) in enumerate(ranked, start=1):
    print(f"{position}. {team} {points}")