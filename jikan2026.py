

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
for anime in anime_list:
    if anime["score"] > 9.0:
        print(anime["title"], anime["score"])
        count += 1
print(f"There were {count} animes above the rating of 9.0") """



# ------------------------------------------------------------
# Q2. Accumulator
# Calculate and print the average score of all the anime
# in the list. Round the answer to 2 decimal places.
# ------------------------------------------------------------
count = 0
for anime in anime_list:
    count += anime["score"]
anime_average = count / len(anime_list)
rounded_average = round(anime_average, 2)
print(f"The average of all the scores is {rounded_average}")




# ------------------------------------------------------------
# Q3. Finding the maximum
# Print the title and episode count of the anime that has the
# most episodes.
# Hint: look closely at the "episodes" values. Does every
# anime have a number?
# ------------------------------------------------------------
""" episode_count = []
the_anime = []
for anime in anime_list:
    try:
        episode_count.append(anime["episodes"])
        the_anime.append(anime["title"])
        most = max(episode_count)
        mos = max(the_anime)
    except:
        continue
print(f"{mos} has {most} episodes") """



# ------------------------------------------------------------
# Q4. Nested lists
# Each anime has a "genres" list. Each item in that list is a
# dictionary with a "name" key (for example, "Comedy").
# Print the title of every anime that has the genre "Comedy".
# ------------------------------------------------------------
""" anime_genre = []
for anime in anime_list:
    for genre in anime["genres"]:
        if genre["name"].lower() == "comedy":
            anime_genre.append(anime["title"])
            break
        
print(anime_genre) """




