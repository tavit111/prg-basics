###
# Filters employees whose surnames start with J
#

employees = [
    "SMITH Lucy",
    "JONES Janet",
    "LEE Jerry",
    "JACKSON Peter",
    "JOHNSON Rick",
    "LEWIS Terry",
    "CLARKE Robin"
]

# Filter employees
emp_J = list(filter(lambda e: e.startswith("J"), employees))

# Display results
for employee in emp_J:
    print(employee)