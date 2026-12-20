def points_for(goals_for, goals_against):
    if goals_for > goals_against:
        return 3
    elif goals_for < goals_against:
        return 0
    else:
        return 1
    
class Team:
    def __init__(self, name):
        self.name = name
        self.pts = 0
        self.gf = 0
        self.ga = 0

    def goal_diff(self):
        return self.gf - self.ga

    def record(self, goals_for, goals_against):
        self.pts += points_for(goals_for, goals_against)
        self.gf += goals_for
        self.ga += goals_against