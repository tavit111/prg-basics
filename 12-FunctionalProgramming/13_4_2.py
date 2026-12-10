# lista z wszystkimi predkosciami, ktore zlapal fotoradar
speeds = [48, 47, 54, 50, 42, 68, 39, 46]

# filter() przesiewa liste i zostawia tylko te predkosci (s), ktore sa wieksze niz 50
too_high = list(filter(lambda s: s > 50, speeds))

# wypisuje wszystkie pomiary i te przekroczone (join skleja liczby po przecinku bez nawiasow listy)
print(f"Recorded values: {','.join(map(str, speeds))}")
print(f"Speed too high: {','.join(map(str, too_high))}")