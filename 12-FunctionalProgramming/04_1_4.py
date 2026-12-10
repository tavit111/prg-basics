# funkcja anonimowa (lambda) przeliczajaca metry na sekunde na km/h
# zamiast bloku def zapisuje wszystko w jednej linijce pod nazwa ms_to_kmh
ms_to_kmh = lambda ms: ms * 3.6

# zapisuje dwie przykladowe predkosci z polecenia do przeliczenia
speed1 = 10
speed2 = 35

# odpalam moja lambde dla obu predkosci i wypisuje gotowy wynik na ekranie
print(f"{speed1} m/s = {ms_to_kmh(speed1)} km/h")
print(f"{speed2} m/s = {ms_to_kmh(speed2)} km/h")