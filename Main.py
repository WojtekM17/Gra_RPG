import random
class Postac:
    def __init__(self,hp,nazwa,atak):
        self.hp = hp
        self.nazwa = nazwa
        self.atak = atak
    def atakowanie(self,Potwor):
        Potwor.hp_potwora -= self.atak
        print(f"{self.nazwa} zadał {self.atak} obrażeń")

class Potwor:
    def __init__(self,hp_potwora,nazwa_potwora,atak_potwora):
        self.hp_potwora = hp_potwora
        self.nazwa_potwora = nazwa_potwora
        self.atak_potwora = atak_potwora
    def atakowanie_potwora(self,gracz):
        gracz.hp -= self.atak_potwora
        print(f"{self.nazwa_potwora} zadał {self.atak_potwora} obrażeń")
gracz = Postac(150,"Gracz",15)

los = random.randint(1,2)
if los == 1:
    potwor1 = Potwor(100,"Smok",10)
elif los == 2:
    potwor1 = Potwor(75,"Diabelstwo",25)

while True:
    print("Przemierzasz przez ciemny korytasz podziemi.")
    print("Zauwarzyłeś potwora")
    print("Co robisz?")
    print("1 - Walczysz")
    print("2 - Omijasz go")
    print("3 - Uciekasz")
    wybor = int(input(": "))

    if wybor == 1:
        print("Rozpoczyna sie walka")
        while gracz.hp > 0 and potwor1.hp_potwora > 0:
            print("Atakujesz przeciwnika")
            gracz.atakowanie(potwor1)
            print(f"Potwór ma {potwor1.hp_potwora} hp")
            print("Atakuje potwór")
            potwor1.atakowanie_potwora(gracz)
            print(f"Masz {gracz.hp} hp")
        if gracz.hp > 0:
            print("Udało ci się uciec")
            break
    elif wybor == 2:
        print("Biegniesz obok potwora i na samym koncu cie zauważa")
        los2 = random.randint(1,2)
        if los2 == 1:
            print("Udało ci się uciec")
        elif los2 == 2:
            print("Potwór cię dopadł")
        break
    elif wybor == 3:
        print("Uciekasz od potwora ale napotykasz blokade")
        los3 = random.randint(1,2)
        if los3 == 1:
            print("Potwór cie nie zauważył, przechodzisz obok niego")
        elif los3 == 2:
            print("Potwor cie znajduje")
        break