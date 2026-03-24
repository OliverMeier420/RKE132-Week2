"""
Kirjuta programm, mis küsib kasutajalt tema perekonnanime ja sugu (vali „m“ või „n“).
Programm tervitab kasutajat vastavalt soole:
Kui kasutaja valib „m“, väljasta: „Tere, härra [Perekonnanimi]!“
Kui kasutaja valib „n“, väljasta: „Tere, proua [Perekonnanimi]!“
Kui kasutaja sisestab midagi muud, väljasta: „Tere tulemast, [Perekonnanimi]! (sugu ei olegi tähtis).
"""

#Alusta programmi
#Küsi kasutajalt perekonnanime
#Küsi kasutajalt sugu (M või N)
#Kui kasutaja valib „m“, väljasta: „Tere, härra [Perekonnanimi]!
#Kui kasutaja valib „n“, väljasta: „Tere, proua [Perekonnanimi]!
#Kui kasutaja sisestab midagi muud, väljasta: „Tere tulemast, [Perekonnanimi]! (sugu ei olegi tähtis).
#Lõpeta programm

perekonnanimi = input("Mis on teie perekonnanimi?")
sugu = input("Kas te olete mees või naine?")


if sugu == "m":
    print(f"Tere, härra {perekonnanimi}")
elif sugu == "n":
    print(f"Tere, proua {perekonnanimi}")
else:
    print(f"Tere tulemast, {perekonnanimi}")
