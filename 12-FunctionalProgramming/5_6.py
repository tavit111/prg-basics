###
# Formats employee names using map and lambda
#

employees = [
    ("Smith", "Lucy"),
    ("Jones", "Janet"),
    ("Lee", "Jerry"),
    ("Jackson", "Peter"),
    ("Johnson", "Rick"),
    ("Lewis", "Terry"),
    ("Clarke", "Robin")
]

# Format employee names
result = list(map(lambda e: f"{e[0].upper()}, {e[1]}", employees))

# Display results
for employee in result:
    print(employee)