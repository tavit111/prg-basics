# lista z ocenami od pieciu sedziow dla kazdego z czterech skoczkow
scores = [
    (17, 15, 16, 17, 15),
    (16, 18, 19, 17, 19),
    (19, 15, 15, 19, 18),
    (18, 17, 19, 15, 16)
]

# map() bierze oceny jednego skoczka (jako s), sumuje wszystkie i odejmuje najmniejsza (min) oraz najwieksza (max)
total_points = list(map(lambda s: sum(s) - min(s) - max(s), scores))

# wypisuje gotowa liste punktow zdobytych przez zawodnikow
print(total_points)