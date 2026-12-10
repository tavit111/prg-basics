# funkcja anonimowa (lambda) sprawdzajaca czy liczba jest parzysta
# operator % zwraca reszte z dzielenia przez 2 - jak reszta wynosi 0, to liczba jest parzysta (True)
is_even = lambda number: number % 2 == 0

# testuje funkcje na dwoch przykladowych liczbach (parzystej i nieparzystej)
num1 = 8
num2 = 5

# wypisuje wyniki sprawdzenia dla obu liczb
print(f"Is {num1} even? {is_even(num1)}")
print(f"Is {num2} even? {is_even(num2)}")