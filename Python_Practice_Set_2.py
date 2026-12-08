"""
PYTHON PRACTICE SET 2 — ANIMAL RESCUE DATA
Practice topics: lists, dictionaries, nested lists, filtering, accumulators,
averages, counting, finding maximums, missing values, and functions.

Instructions:
- Read each question carefully.
- Write your code underneath the question.
- Do not change the data unless a question tells you to.
- Some values are strings, numbers, lists, or None.
"""

animals = [
    {"name": "Milo", "species": "Cat", "age": 3, "weight": 4.5,
     "traits": ["Calm", "Friendly"]},
    {"name": "Luna", "species": "Dog", "age": 5, "weight": 18.2,
     "traits": ["Playful", "Friendly"]},
    {"name": "Pip", "species": "Rabbit", "age": 2, "weight": 1.8,
     "traits": ["Quiet"]},
    {"name": "Max", "species": "Dog", "age": 7, "weight": 22.0,
     "traits": ["Calm", "Protective"]},
    {"name": "Coco", "species": "Cat", "age": None, "weight": 3.9,
     "traits": ["Playful"]},
    {"name": "Nibbles", "species": "Hamster", "age": 1, "weight": 0.2,
     "traits": ["Quiet", "Friendly"]},
    {"name": "Bella", "species": "Dog", "age": 4, "weight": 16.5,
     "traits": ["Playful", "Energetic"]}
]

adoption_events = [
    {"event": "Spring Fair", "adoptions": [3, 5, 2, 4]},
    {"event": "School Visit", "adoptions": [1, 2, 3]},
    {"event": "Community Day", "adoptions": [6, 4, 5, 3, 2]}
]

# Q1. Filtering
# Create and print a list of the names of all dogs.
dogs = []
for animal in animals:
    if animal["species"] == "Dog":
        dogs.append(animal["name"])
print(dogs)

# Q2. Filtering with two conditions
# Create and print a list of animal names for animals that weigh more than 3 kg
# AND have the trait "Friendly".
# Remember that "Friendly" is inside a list.
heavy = []
for animal in animals:
    for trait in animal["traits"]:
        if animal["weight"] > 3.0 and trait == "Friendly":
            heavy.append(animal["name"])
print(heavy)

# Q3. Accumulator and average
# Calculate the average weight of all animals.
# Print the result rounded to 2 decimal places.
total = 0
count = 0
for animal in animals:
    total += animal["weight"]
    count += 1
average = total / count
print(round(average, 2),"kg")

# Q4. Counting with a dictionary
# Count how many animals there are of each species.
# Expected structure example: {"Dog": 3, "Cat": 2, ...}
type = {}
for animal in animals:
    if animal["species"] in type:
        type[animal["species"]] += 1
    else:
        type[animal["species"]] = 1
print(type)

# Q5. Missing values
# Calculate the average age of the animals that have a known age.
# Do not include None in the total or the count.
total = 0
count = 0
for animal in animals:
    try:
        total += animal["age"]
        count += 1
    except:
        continue
average = total / count
print(round(average, 2),"years")

# Q6. Nested lists and accumulators
# Calculate the total number of adoptions across all events.
# You will need to loop through the events and then through each event's
# "adoptions" list.
amount = 0
for event in adoption_events:
    for adoption in event["adoptions"]:
        amount += adoption
print(amount)



# Q7. Find the maximum
# Find the animal with the greatest weight.
# Print the animal's name and weight.
weights = []
for animal in animals:
    weights.append(animal["weight"])

greatest_weight = max(weights)

for animal in animals:
    if animal["weight"] == greatest_weight:
        print(animal["name"], greatest_weight)

weights = [animal["weight"] for animal in animals]
greatest_weight = max(weights)

for animal in animals:
    if animal["weight"] == greatest_weight:
        print(animal["name"], greatest_weight)

# Q8. Function
# Write a function called find_by_trait(animal_list, chosen_trait).
# Return a list of animal names that have that trait.
# Test the function with "Playful".


# Q9. Challenge — dictionary of totals
# Create a dictionary where each event name is the key and the total
# adoptions at that event is the value.
# Example structure: {"Spring Fair": 14, ...}
