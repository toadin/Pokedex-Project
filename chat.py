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

anime_list = [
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
print(best_scores(anime_list))

