import random
x = None
liczba = random.randint(0, 10)
while x != liczba:
    x = int(input("podaj liczbę: "))
print("wygrałeś")