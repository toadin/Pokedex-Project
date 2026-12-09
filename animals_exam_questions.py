# ============================================================
# Python Exam: Animals (animals.json)
# Name: ______________________    Date: ______________
# ============================================================
# Keep animals.json in the same folder as this file.
# Write your code in the space under each question.
# Use print() so your output is visible.

import json

with open("animals.json", "r", encoding="utf-8") as f:
    data = json.load(f)

animals = data["animals"]   # a list of 30 animals (each one is a dictionary)


# ------------------------------------------------------------
# Q1. Filtering and counting (nested dictionary)
# Each animal has a "conservation" dictionary, and that
# dictionary has a "status" key (for example, "Vulnerable").
# Print the name of every animal whose conservation status is
# "Endangered". Then print how many there were.
# ------------------------------------------------------------
endangered = []
for animal in animals:
    if animal["conservation"]["status"] == "Endangered":
        endangered.append(animal["name"])
print(endangered, len(endangered))



# ------------------------------------------------------------
# Q2. Accumulator
# Calculate and print the average "lifespan_years" of all the
# animals. Round the answer to 2 decimal places.
# Hint: look closely at the "lifespan_years" values. Does every
# animal have one? What type of data is it stored as?
# ------------------------------------------------------------
total = 0
count = 0
for animal in animals:
    try:
        lifespan = float(animal["lifespan_years"])
        total += lifespan
        count += 1
    except:
        continue

average = total / count
print(round(average, 2))




# ------------------------------------------------------------
# Q3. Finding the maximum
# Print the name and "weight_kg" of the heaviest animal.
# ------------------------------------------------------------
heaviest = 0
animal_name = []
for animal in animals:
    if animal["weight_kg"] > heaviest:
        heaviest = animal["weight_kg"]
        animal_name = animal["name"]
print(animal_name, heaviest)



# ------------------------------------------------------------
# Q4. Nested lists
# Each animal has a "habitats" list (for example,
# ["Forest", "Mountains"]).
# Print the name of every animal that has "Ocean" in its
# habitats list. Then print how many there were.
# ------------------------------------------------------------
water = []
for animal in animals:
    for habitat in animal["habitats"]:
        if habitat == "Ocean":
            water.append(animal["name"])
print(water, len(water))





