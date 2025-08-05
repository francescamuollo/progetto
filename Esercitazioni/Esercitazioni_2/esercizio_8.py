giocatore_uno = input("nome giocatore 1")
giocatore_due = input("nome giocatore 2")
mossa_1 = input(f"{giocatore_uno} Scegli (S,C,F)")
mossa_2 = input(f"{giocatore_due} Scegli (S,C,F)")
if mossa_1 == mossa_2:
    print("parità")
elif (mossa_1 == "S" and mossa_2 == "F") or \
     (mossa_1 == "C" and mossa_2 == "S") or \
     (mossa_1 == "F" and mossa_2 == "C"):
        print(f"{giocatore_uno} ha vinto")
else:
    print(f"{giocatore_due} ha vinto")
