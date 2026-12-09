###
# Displays countries with at least 10 Olympic medals
#

medals = [
    {"country": "Denmark", "gold": 2, "silver": 4, "bronze": 6},
    {"country": "Finland", "gold": 5, "silver": 0, "bronze": 4},
    {"country": "USA", "gold": 12, "silver": 5, "bronze": 11},
    {"country": "Peru", "gold": 0, "silver": 1, "bronze": 7}
]

# Filter countries with at least 10 medals
result = list(filter(
    lambda c: c["gold"] + c["silver"] + c["bronze"] >= 10,
    medals
))

# Display results
print("COUNTRIES WITH AT LEAST 10 MEDALS")

for country in result:
    print(f'{country["country"]}: {country["gold"]},{country["silver"]},{country["bronze"]}')