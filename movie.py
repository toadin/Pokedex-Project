# ============================================================
# Python Exam: Movies (movies.json)
# Name: ______________________    Date: ______________
# ============================================================
# Keep movies.json in the same folder as this file.
# Write your code in the space under each question.
# Use print() so your output is visible.

import json

with open("movies.json", "r", encoding="utf-8") as f:
    movies = json.load(f)   # a list of 14,117 movies (each one is a dictionary)


# ------------------------------------------------------------
# Q1. Filtering and counting
# Each movie has a "cast" list of actor names.
# Print the title, year, and number of cast members of every
# movie that has more than 45 people in its cast.
# Then print how many movies there were.
# Hint: len() tells you how long a list is.
# ------------------------------------------------------------
""" cast = []
for movie in movies:
    if len(movie["cast"]) > 45:
        cast.append([movie["title"], movie["year"], len(movie["cast"])])
print(cast, len(cast)) """


# ------------------------------------------------------------
# Q2. Accumulator
# Calculate and print the average "thumbnail_width" of all the
# movies. Round the answer to 2 decimal places.
# Hint: look closely at the movies. Does every movie have a
# thumbnail_width?
# ------------------------------------------------------------

""" count = 0
total = 0
for movie in movies:
    try:
        total += movie["thumbnail_width"]
        count += 1
    except:
        continue
    average = total / count
        
print(round(average, 2)) """


# ------------------------------------------------------------
# Q3. Finding the maximum
# Print the title, year, and cast size of the movie with the
# largest cast.
# ------------------------------------------------------------
""" largest_cast = 0
movie_title = []
movie_year = []
for movie in movies:
    if len(movie["cast"]) > largest_cast:
        largest_cast = len(movie["cast"])
        movie_title = movie["title"]
        movie_year = movie["year"]
print(movie_title, movie_year, largest_cast) """
    





# ------------------------------------------------------------
# Q4. Nested lists
# Each movie has a "genres" list (for example, ["Comedy", "Drama"]).
# Print the title and year of every movie that has the genre
# "Western" AND was released in 2020 or later.
# Then print how many there were.
# ------------------------------------------------------------
western = []
for movie in movies:
    for genre in movie["genres"]:
        if genre == "Western" and movie["year"] >= 2020:
            western.append(movie["title"])
print(len(genre))
            



# ------------------------------------------------------------
