# tworze liste liczb od 1 do 20 (w range trzeba dac 21, bo ostatniej liczby nie bierze)
numbers = list(range(1, 21))

# map() bierze kazda liczbe z listy jako x i podnosi ja do 3 potegi (** 3 to potegowanie)
third_powers = list(map(lambda x: x ** 3, numbers))

# wypisuje gotowa liste trzecich poteg na ekranie
print(third_powers)