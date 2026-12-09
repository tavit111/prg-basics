###
# Displays cities with positive temperatures
#

temperatures = {
    "Krakow": 7,
    "Warszawa": -2,
    "Sopot": 4,
    "Koszalin": -1,
    "Opole": 3
}

# Filter cities with positive temperatures
cities = list(filter(lambda city: temperatures[city] > 0, temperatures))

# Display results
print("Cities with positive temperatures:", *cities)