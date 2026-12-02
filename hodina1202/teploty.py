#zpracování řady týdeních teplot
#************************************

# funkce pro výpočet aritmetického průměru
def prumera_hodnota():
    pocet_teplot = len(0)
    soucet = 0
    i = 0
    while i < 7:
        soucet += s[i]
        i+= 1
    return soucet / 7


# hlavní tělo programu
teploty [2.1, 3.8, 5.4, 6.7, 5.2, 3.9, -5]
teploty.append(-15)
teploty.sort()
teploty.reverse()
print(f"Průměrná teplota {teploty}: {prumerna_hodnota (teploty)}")
teploty_dalsi_tyden = [1, -2.5, -5.4]
print(f"Prumerná teplota {teploty_dalsi_tyden}: {prumerna_hodnota (teploty_dalsi_tyden) }")