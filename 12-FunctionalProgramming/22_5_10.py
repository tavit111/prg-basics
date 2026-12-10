import matplotlib.pyplot as plt

# slownik z miastami i ich temperaturami
temperatures = {"Krakow": 7, "Warszawa": -2, "Sopot": 4, "Koszalin": -1, "Opole": 3}

# map() wyciaga same nazwy miast ze slownika do pierwszej listy na os x
cities = list(map(lambda city: city, temperatures))

# map() wyciaga temperatury dla kazdego miasta do drugiej listy na os y
temps = list(map(lambda city: temperatures[city], temperatures))

# rysuje wykres slupkowy z tych dwoch list
plt.bar(cities, temps)

# dodaje tytul wykresu i opisy obu osi
plt.title("Temperatures in cities")
plt.xlabel("City")
plt.ylabel("Temperature (°C)")

# wyswietlam okno z gotowym wykresem
plt.show()