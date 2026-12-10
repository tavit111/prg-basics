# zapisuje cale zdanie jako jeden tekst
sentence = "I completely agree with you"

# sentence.split() tnie zdanie po spacjach na liste pojedynczych slow
# map() bierze kazde slowo z tej listy (jako x) i funkcja len(x) liczy ile ma liter
result = list(map(lambda x: len(x), sentence.split()))

# wypisuje oryginalny tekst oraz gotowa liste z liczba liter
print(f"Text: {sentence}")
print(f"No. of letters in words: {result}")