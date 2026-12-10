def vyber_kladna(cisla):
    novy = []
    i = 0

    while i < len(cisla):
        if cisla[i] > 0:
            novy.append(cisla[i])
        i += 1

    return novy