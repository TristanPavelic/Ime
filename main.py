# ... (funkcije ostanejo enake)

if izbira == "0":
    print("Izhod iz programa. Nasvidenje!")
elif izbira == "1":
    x = float(input("Prvo število: "))
    y = float(input("Drugo število: "))
    print(f"--- Rezultat seštevanja: {x} + {y} = {sestej(x, y)} ---")
elif izbira == "2":
    x = float(input("Prvo število: "))
    y = float(input("Drugo število: "))
    print(f"--- Rezultat odštevanja: {x} - {y} = {odstej(x, y)} ---")
elif izbira == "3":
    x = float(input("Prvo število: "))
    y = float(input("Drugo število: "))
    print(f"--- Rezultat množenja: {x} * {y} = {pomnozi(x, y)} ---")
elif izbira == "4":
    x = float(input("Prvo število: "))
    y = float(input("Drugo število: "))
    print(f"--- Rezultat deljenja: {x} / {y} = {deli(x, y)} ---")
else:
    print("Neveljavna izbira!")