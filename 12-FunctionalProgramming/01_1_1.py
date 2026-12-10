# zwykla funkcja liczaca srednia arytmetyczna z dwoch liczb (jeszcze bez lambdy)
def mean(x, y):
    # dodaje obie liczby w nawiasie i dziele przez 2, a wynik zwracam
    return (x + y) / 2

# pobieram dwie liczby calkowite z klawiatury
n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))

# wywoluje moja funkcje mean dla wpisanych liczb i zapisuje wynik
result = mean(n1, n2)

# wypisuje gotowy wynik na ekranie
print(f'The arithmetic mean of the numbers {n1} and {n2} is {result}')