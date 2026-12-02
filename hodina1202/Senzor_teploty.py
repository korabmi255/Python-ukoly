# 1. Funkce pro průměrnou teplotu
def prumerna_hodnota(seznam):
    soucet = 0
    i = 0
    while i < len(seznam):
        soucet += seznam[i]
        i += 1
    return soucet / len(seznam)

# 2. Funkce pro nejnižší teplotu
def nejnizsi_teplota(seznam):
    minimum = seznam[0]
    i = 0
    while i < len(seznam):
        if seznam[i] < minimum:
            minimum = seznam[i]
        i += 1
    return minimum

# 3. Funkce pro počet podprůměrných dnů
def pocet_podprumernych(seznam):
    prumer = prumerna_hodnota(seznam)
    pocet = 0
    i = 0
    while i < len(seznam):
        if seznam[i] < prumer:
            pocet += 1
        i += 1
    return pocet

# Hlavní tělo programu - načtení 7 teplot
teploty = []
i = 0
while i < 7:
    t = float(input(f"Zadej teplotu pro {i + 1}. den: "))
    teploty.append(t)
    i += 1

# Výpis výsledků
print("Průměrná teplota:", round(prumerna_hodnota(teploty), 1))
print("Nejnižší teplota:", nejnizsi_teplota(teploty))
print("Počet podprůměrných dnů:", pocet_podprumernych(teploty))