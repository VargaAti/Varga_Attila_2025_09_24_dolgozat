"""
B csoport:
Készítsünk programot, amely segíti a burkoló mesterek munkáját.
A szükséges csempe mennyiségének a kiszámításához a program kérje be a terület szélességét és a magasságát centiméterben,
valamint, hogy hány darab csempét vásároltunk már, majd számolja ki a területét (a*b), és
hogy a 20cm*20cm méretű csempék esetén hány darabra van szükség a munka elvégzéséhez (a plusz 10%-ot az illesztések miatt illik rászámolnunk).
A program azt is állapítsa meg, és közölje a felhasználóval, hogy kell-e még vásárolnunk csempét!
"""
csempe = int(input("Add meg hány darab csempét vásároltál eddig: "))
szelesseg = int(input("Add meg a burkólni kívánt teület szélességét cm-ben: "))
magassag = int(input("Add meg a burkólni kívánt terület magasságát cm-ben: "))
terulet = szelesseg * magassag
csempemeret = 20 * 20
szukesgesdb = (terulet / csempemeret) *1.1
if csempe >= szukesgesdb:
    print("Nem kell venned csempét.")
else:
    print(f"{szukesgesdb - csempe} darab csempét kell még vásárolnod.")