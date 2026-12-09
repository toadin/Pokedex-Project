"""
PYTHON PRACTICE SET 1 — LIBRARY DATA
Practice topics: lists, dictionaries, nested loops, filtering, accumulators,
averages, counting, missing values, and functions.

Instructions:
- Read each question carefully.
- Write your code underneath the question.
- Do not change the data unless a question tells you to.
- Some records have missing values (None).
"""

books = [
    {"title": "The Hobbit", "author": "J.R.R. Tolkien", "pages": 310,
     "rating": 4.8, "genres": ["Fantasy", "Adventure"]},
    {"title": "Dune", "author": "Frank Herbert", "pages": 412,
     "rating": 4.6, "genres": ["Science Fiction", "Adventure"]},
    {"title": "The Giver", "author": "Lois Lowry", "pages": 208,
     "rating": 4.1, "genres": ["Science Fiction", "Dystopian"]},
    {"title": "Wonder", "author": "R.J. Palacio", "pages": 315,
     "rating": 4.5, "genres": ["Fiction", "Family"]},
    {"title": "Unknown", "author": "A. Writer", "pages": None,
     "rating": 3.9, "genres": ["Mystery"]},
    {"title": "The Martian", "author": "Andy Weir", "pages": 369,
     "rating": 4.7, "genres": ["Science Fiction", "Adventure"]},
    {"title": "Coraline", "author": "Neil Gaiman", "pages": 159,
     "rating": 4.3, "genres": ["Fantasy", "Horror"]}
]

# Q1. Filtering
# Create a list containing the titles of books with a rating of 4.5 or higher.
# Print the list.
good = []
for book in books:
    if book["rating"] >= 4.5:
        good.append(book["title"])
print(good)

# Q2. Filtering with missing data
# Create a list of titles for books that have more than 300 pages.
# Some books do not have a page count. Skip those books without crashing.
pages = []
for book in books:
    try:
        if book["pages"] > 300:
            pages.append(book["title"])
    except:
        continue
print(pages)

# Q3. Accumulator and average
# Calculate the average rating of all books.
# Print the average rounded to 2 decimal places.
total = 0
count = 0
for book in books:
    total += book["rating"]
    count += 1
average = total / count
print(round(average, 2))

# Q4. Counting with a dictionary
# Count how many books belong to each genre.
# A book can have more than one genre, so use a nested loop.
# Expected structure example: {"Fantasy": 2, "Adventure": 3, ...}
genre_count = {}
for book in books:
    for genre in book["genres"]:
        if genre in genre_count:
            genre_count[genre] += 1
        else:
            genre_count[genre] = 1
print(genre_count)

# Q5. Find the highest value
# Find the book with the greatest number of pages.
# Print its title and page count. Ignore books with missing page counts.
pages = 0
title = []
for book in books:
    try:
        if book["pages"] > pages:
            title = book["title"]
            pages = book["pages"]
    except:
        continue
print(title, pages)


# Q6. Build a new list of dictionaries
# Create a list containing a dictionary for each book with a rating of 4.5 or higher.
# Each new dictionary should contain only "title" and "rating".
high = []
for book in books:
    if book["rating"] >= 4.5:
        high.append({
            "title": book["title"],
            "rating": book["rating"]
        })
print(high)

# Q7. Function
# Write a function called get_titles_by_genre(book_list, chosen_genre).
# It should return a list of titles for books that include the chosen genre.
# Test it with "Adventure".
def get_titles_by_genre(book_list, chosen_genre):
    thelist = []
    for book in book_list:
        if chosen_genre in book["genres"]:
            thelist.append(book["title"])
    return thelist
print(get_titles_by_genre(books, "Adventure"))


# Q8. Challenge — count words/categories
# Make a dictionary that counts how many books each author has in this dataset.
# Print the dictionary.
