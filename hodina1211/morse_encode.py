# funkce, ktera odstrani diakritiku velkych pismen
def no_diakr(text):
    text = text.upper()
    s_diaktritikou = [ "Á", "Č", "Ď", "É", "Ě", "Í", "Ň", "Ó", "Ř", "Š", "Ť", "Ú", "Ů", "Ý", "Ž" ]
    bez_diakritiky = [ "A", "C", "D", "E", "E", "I", "N", "O", "R", "S", "T", "U", "U", "Y", "Z" ]
    text_vystup = ""
    j = 0
    while j < len(text):
        pismeno = text[j]
        i = 0
        while i < len(s_diaktritikou):
            if pismeno == s_diaktritikou[i]:
                pismeno = bez_diakritiky[i]
                break
            i = i + 1
        text_vystup = text_vystup + pismeno
        j = j + 1
    return text_vystup

# funkce pro preklad jednoho pismena
def preloz_znak(hledany_znak):
    abeceda = [
        "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
        "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"
    ]
    morseovka = [
        ".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---", "-.-", ".-..", "--",
        "-.", "---", ".--.", "--.-", ".-.", "...", "-", "..-", "...-", ".--", "-..-", "-.--", "--.."
    ]
    
    kod = ""
    i = 0
    while i < len(abeceda):
        if hledany_znak == abeceda[i]:
            kod = morseovka[i]
            break
        i = i + 1
    return kod

# funkce pro zakodovani cele vety
def zakoduj_vetu(veta):
    veta = no_diakr(veta)
    vysledek = ""
    j = 0
    while j < len(veta):
        znak = veta[j]
        if znak == " ":
            vysledek = vysledek + "/"
        else:
            prelozeno = preloz_znak(znak)
            if prelozeno != "":
                vysledek = vysledek + prelozeno + "/"
        j = j + 1
    return vysledek

# hlavni program
veta = input("Zadej vetu: ")
vysledek = zakoduj_vetu(veta)
print(vysledek)