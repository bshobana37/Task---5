people = [
    {"name": "John", "age": 25},
    {"name": "Alice", "age": 17},
    {"name": "Bob", "age": 30},
    {"name": "Eve", "age": 15}
]

# Filter age >= 18
adults = filter(lambda p: p["age"] >= 18, people)

# Map names
names = list(map(lambda p: p["name"], adults))

print(names)
