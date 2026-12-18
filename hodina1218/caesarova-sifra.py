#algoritmus který implmentuje princip vytvoření Caesarovy šifry
def caesar_encode(vstup,posun):
    vystup =""
    index = 0
    while index<len(vstup):
        znak= vstup[index]
        kod = ord (znak)
        if kod>=65 and kod<=90:
            kod += posun
            if kod>90:           #pro písmena X,Y,Z to přetékalo za abecedu 
                kod -= 26
            vystup += chr(kod)
        index += 1
    return vystup


sifrovany_text= "Ahoj"
sifra = caesar_encode(sifrovany_text, 3)
print(f"Text:{sifrovany_text}, šifra:{sifra}")
