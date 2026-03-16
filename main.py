# Seznam za hranjenje zgodovine
zgodovina = []

def shrani_zgodovino(zapis):
    zgodovina.append(zapis)
    if len(zgodovina) > 3:
        zgodovina.pop(0)  # Odstrani najstarejši izračun, da ostanejo le zadnji 3

def sestej(a, b): return a + b
def odstej(a, b): return a - b
def pomnozi(a, b): return a * b
def deli(a, b):
    if b == 0: return "Napaka: Deljenje z 0"
    return a / b

while True:
    print("\n--- Mini kalkulator ---")
    print("1 = seštevanje | 2 = odštevanje | 3 = množenje | 4 = deljenje | 5 = zgodovina | 0 = izhod")
    
    izbira = input("Kaj želiš narediti?: ")

    if izbira == "0":
        print("Izhod iz programa. Nasvidenje!")
        break
    elif izbira == "5":
        print(f"Zgodovina zadnjih izračunov: {zgodovina}")
        continue
    elif izbira in ["1", "2", "3", "4"]:
        x = float(input("Prvo število: "))
        y = float(input("Drugo število: "))
        
        if izbira == "1":
            rez = sestej(x, y)
            zapis = f"{x} + {y} = {rez}"
        elif izbira == "2":
            rez = odstej(x, y)
            zapis = f"{x} - {y} = {rez}"
        elif izbira == "3":
            rez = pomnozi(x, y)
            zapis = f"{x} * {y} = {rez}"
        elif izbira == "4":
            rez = deli(x, y)
            zapis = f"{x} / {y} = {rez}"
        
        print(f"--- Rezultat: {zapis} ---")
        shrani_zgodovino(zapis)
    else:
        print("Neveljavna izbira!")