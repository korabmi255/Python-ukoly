def prvni_vetsi_nez(cisla, prah):
    i = 0

    while i < len(cisla):
        if cisla[i] > prah:
            return cisla[i]
        i += 1

    return None