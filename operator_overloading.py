import datetime


class CricketPlayer:
    team_size = 11

    def __init__(self, first_name, last_name, birth_year, team_name):
        self.first_name = first_name
        self.last_name = last_name
        self.birth_year = birth_year
        self.team_name = team_name
        self.score = []

    def add_score(self, score):
        self.score.append(score)

    def get_average_score(self):
        return sum(self.score) / len(self.score)

    def get_age(self):
        now = datetime.datetime.now()
        return now.year - self.birth_year

    def __str__(self):
        return f"{self.first_name} {self.last_name}, the cricket player from {self.team_name}"

    def __lt__(self, other):
        self_average_score = self.get_average_score()
        other_average_score = other.get_average_score()
        return self_average_score < other_average_score

    def __eq__(self, other):
        self_age = self.get_age()
        other_age = other.get_age()
        return self_age == other_age

virat = CricketPlayer('Virat', 'Kohli', 1988, 'India')
virat.add_score(37)
virat.add_score(100)
virat.add_score(23)


# print(f"first_name {virat.first_name}")
# print(f"last_name {virat.last_name}")
# print(f"birth year {virat.birth_year}")
# print(f"scores {virat.score}")
# print(f"Avg score {virat.get_average_score()}")
# print(f"Age {virat.get_age()}")

david = CricketPlayer('david', 'warner', 1988, 'Australia')
david.add_score(37)
david.add_score(23)
david.add_score(85)

print(virat.get_average_score())
print(david.get_average_score())

print(virat == david)