

import json

with open("Jikan.json", "r", encoding="utf-8") as f:
    data = json.load(f)

anime_list = data["data"]   # a list of 25 anime (each one is a dictionary)


# ------------------------------------------------------------
# Q1. Filtering and counting
# Print the title and score of every anime with a score
# greater than 9.0. Then print how many there were.
# ------------------------------------------------------------
""" count = 0
animes = []
for anime in anime_list:
    if anime["score"] > 9.0:
        count += 1
        animes.append([anime["title"], anime["score"]])
print(animes, f"There were {count} animes with a score above 9.0") """



# ------------------------------------------------------------
# Q2. Accumulator
# Calculate and print the average score of all the anime
# in the list. Round the answer to 2 decimal places.
# ------------------------------------------------------------
""" count = 0
total = 0
for anime in anime_list:
    total += anime["score"]
    count += 1
anime_average = total / count
rounded_average = round(anime_average, 2)
print(rounded_average)
 """



# ------------------------------------------------------------
# Q3. Finding the maximum
# Print the title and episode count of the anime that has the
# most episodes.
# Hint: look closely at the "episodes" values. Does every
# anime have a number?
# ------------------------------------------------------------
highest_episodes = 0
anime_title = []

for anime in anime_list:
    try:
        if anime["episodes"] > highest_episodes:
            highest_episodes = anime["episodes"]
            anime_title = anime["title"]
    except:
        continue

print("Title:", anime_title, "Episodes:", highest_episodes)
    
# ------------------------------------------------------------
# Q4. Nested lists
# Each anime has a "genres" list. Each item in that list is a
# dictionary with a "name" key (for example, "Comedy").
# Print the title of every anime that has the genre "Comedy".
# ------------------------------------------------------------
""" anime_genre = []
for anime in anime_list:
    for genre in anime["genres"]:
        if genre["name"] == "comedy":
            anime_genre.append(anime["title"])
            break
        
print(anime_genre) """




