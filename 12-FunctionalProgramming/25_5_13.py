import matplotlib.pyplot as plt

# lista slownikow z danymi o medalach dla kazdego kraju
medals = [
    {"country": "Denmark", "gold": 2, "silver": 4, "bronze": 6},
    {"country": "Finland", "gold": 5, "silver": 0, "bronze": 4},
    {"country": "USA", "gold": 12, "silver": 5, "bronze": 11},
    {"country": "Peru", "gold": 0, "silver": 1, "bronze": 7}
]

# map() wyciaga z kazdego slownika sama nazwe kraju do pierwszej listy na os x
countries = list(map(lambda c: c["country"], medals))

# drugi map() sumuje zlote, srebrne i brazowe medale dla kazdego kraju do drugiej listy na os y
total_medals = list(map(lambda c: c["gold"] + c["silver"] + c["bronze"], medals))

# rysuje wykres slupkowy z obu gotowych list
plt.bar(countries, total_medals)

# ustawiam tytul wykresu i podpisy obu osi
plt.title("Total medals by country")
plt.xlabel("Country")
plt.ylabel("Total medals")

# wyswietlam okno z wykresem
plt.show()