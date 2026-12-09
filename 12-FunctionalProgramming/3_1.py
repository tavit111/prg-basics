###
# Converts transaction amounts from EUR to PLN
#

transactions_in_eur = [15.90, 38.47, 4.07, 132.70, 9.15]

# Convert EUR to PLN
transactions_in_pln = list(map(lambda x: x * 4.5, transactions_in_eur))

# Display results
for value in transactions_in_pln:
    print(f"{int(value * 100) / 100:.2f}")