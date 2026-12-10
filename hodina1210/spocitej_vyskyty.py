def spocitej_vyskytу(seznam, hledane_cislo):
    i = 0
    pocet = 0

    while i < len(seznam):
        if seznam[i] == hledane_cislo:
            pocet += 1
        i += 1

    return pocet