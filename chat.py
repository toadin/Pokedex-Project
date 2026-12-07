""" numbers = [3, 8, 12, 5, 20, 7, 14]
big_numbers = []
for number in numbers:
    if number > 10:
        big_numbers.append(number)
print(big_numbers) """

""" students = [
    {"name": "Alex", "grade": 85},
    {"name": "Daniel", "grade": 96},
    {"name": "Michael", "grade": 72},
    {"name": "Sarah", "grade": 91},
    {"name": "John", "grade": 68}
]
honor_role = []
for student in students:
    if student["grade"] >= 90:
        honor_role.append(student["name"])
print(honor_role) """

""" anime_list = [
    {"title": "One Piece", "genres": ["Action", "Adventure"]},
    {"title": "Spy x Family", "genres": ["Comedy", "Action"]},
    {"title": "Naruto", "genres": ["Action", "Adventure"]},
    {"title": "Kaguya-sama", "genres": ["Comedy", "Romance"]},
    {"title": "Death Note", "genres": ["Thriller", "Mystery"]}
]
comedy_anime = []
for anime in anime_list:
    for genre in anime["genres"]:
        if genre == "Comedy":
            comedy_anime.append(anime["title"])
print(comedy_anime) """


""" total_numbers = 0
scores = [85, 92, 67, 100, 74, 89, 55]
for number in scores:
    total_numbers += 1
total = sum(scores)
averege = total / total_numbers
print(f"the average is {averege}") """


""" scores = [85, 92, 67, 100, 74, 89, 55]
def calculate_average(scores):
    total = 0
    count = 0
    for number in scores:
        total += number
    for number in scores:
        count += 1
    average = total / count
    return average
print(calculate_average(scores)) """

""" anime_list = [
    {"title": "One Piece", "rating": 9.2},
    {"title": "Naruto", "rating": 8.4},
    {"title": "Death Note", "rating": 9.0},
    {"title": "Demon Slayer", "rating": 8.7},
    {"title": "Attack on Titan", "rating": 9.5},
    {"title": "Spy x Family", "rating": 8.1}
]

def best_scores(anime_list):
    top_anime = []
    for anime in anime_list:
        if anime["rating"] >= 9.0:
            top_anime.append(anime["title"])
    return top_anime
print(best_scores(anime_list)) """

tournaments = [
    {
        "event": "Winter Cup",
        "players": [
            {"name": "Alex", "scores": [85, 92, 78], "rank": 2,
             "games": ["Minecraft", "Fortnite"]},
            {"name": "Sam", "scores": [95, 88, 91], "rank": 1,
             "games": ["Fortnite", "Roblox"]},
            {"name": "Jordan", "scores": [67, 74, 80], "rank": 4,
             "games": ["Minecraft"]}
        ]
    },
    {
        "event": "Spring Cup",
        "players": [
            {"name": "Chris", "scores": [90, 96, 89], "rank": 1,
             "games": ["Roblox", "Minecraft"]},
            {"name": "Taylor", "scores": [72, 85, 79], "rank": 3,
             "games": ["Fortnite", "Roblox"]},
            {"name": "Morgan", "scores": [88, 93, 95], "rank": 2,
             "games": ["Minecraft", "Fortnite", "Roblox"]}
        ]
    },
    {
        "event": "Summer Cup",
        "players": [
            {"name": "Jamie", "scores": [99, 94, 97], "rank": 1,
             "games": ["Fortnite"]},
            {"name": "Riley", "scores": [65, 70, 82], "rank": 5,
             "games": ["Roblox", "Minecraft"]}
        ]
    }
]
""" top_players = []
for cup in tournaments:
    for player in cup["players"]:
        if player["rank"] <= 2:
            top_players.append((player["name"], player["rank"]))
            
print(top_players)

total_score = 0
count = 0
for cup in tournaments:
    for player in cup["players"]:
        for score in player["scores"]:
            total_score += score
            count += 1
average = total_score / count
rounded_average = round(average, 2)
print(rounded_average) """


""" scores = []
for cup in tournaments:
    for player in cup["players"]:
        for score in player["scores"]:
            scores.append((score, player["name"], cup["event"]))
print(max(scores)) """

""" games = {}
for cup in tournaments:
    for player in cup["players"]:
        for game in player["games"]:
            if game in games:
                games[game] += 1
            else:
                games[game] = 1
print(games) """

""" total_score = 0
count = 0
average_score = []
for cup in tournaments:
    for player in cup["players"]:
        total_score = 0
        count = 0
        for score in player["scores"]:
            total_score += score
            count += 1
        average = total_score / count
        rounded_average = round(average, 2)
        if player["rank"] <= 2 and rounded_average >= 85:
                average_score.append([player["name"], cup["event"]])
print(average_score) """

anime_list = [
    {
        "title": "Attack on Titan",
        "rating": 9.1,
        "episodes": 87,
        "genres": ["Action", "Drama"]
    },
    {
        "title": "Naruto",
        "rating": 8.3,
        "episodes": 220,
        "genres": ["Action", "Adventure"]
    },
    {
        "title": "Death Note",
        "rating": 9.0,
        "episodes": 37,
        "genres": ["Mystery", "Thriller"]
    },
    {
        "title": "One Piece",
        "rating": 9.2,
        "episodes": 1100,
        "genres": ["Action", "Adventure"]
    },
    {
        "title": "Haikyuu",
        "rating": 8.7,
        "episodes": 85,
        "genres": ["Sports", "Comedy"]
    }
]

""" def high_rated_anime(anime_list):
    best = []
    for anime in anime_list:
        if anime["rating"] >= 9.0:
            best.append(anime["title"])
    return best

print(high_rated_anime(anime_list))

def most_episodes(anime_list):
    types = {}
    for anime in anime_list:
        for genre in anime["genres"]:
            if genre in types:
                types[genre] += 1
            else:
                types[genre] = 1
    return types
print(most_episodes(anime_list))

def average_episodes(anime_list):
    total = 0
    count = 0
    for anime in anime_list:
        total += anime["episodes"]
        count += 1
    average = total / count
    return round(average, 2)
print(average_episodes(anime_list)) """

def most_episodes(anime_list):
    title = []
    count = 0
    for anime in anime_list:
        if anime["episodes"] > count:
            count = anime["episodes"]
            title = anime["title"]


    return title, count
print(most_episodes(anime_list))




            
        