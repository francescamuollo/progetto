# dichiarazione e istanziazione variabile globale
variabile_globale = 10

# funzione che dichiara una variabile locale e legge la variabile globale
def funzione_uno():
    variabile_locale = 12
    print(variabile_globale + variabile_locale)

# funzione che modifica la variabile globale
def funzione_due():
    global variabile_globale #stiamo dicendo che variabile globale non è una variabile nuova, ma facciamo riferimento alla variabile_globale definita all'inizio
    variabile_globale += 13
    print(variabile_globale)

# proviamo a leggere le variabili
# print(variabile_globale) # possibile
# print(variabile_locale) # impossibile; fuori dalla funzione è inaccessibile perchè quando la funzione ha finito di fare il suo lavoro la variabile viene distrutta

# invocazione funzione di lettura
# funzione_uno()
# funzione_due() #errore perchè non ho definito variabile globale nella funzione due - scrivo global variabile_globale sopra e RIPROVO
# funzione_due()

# definizione di una funzione anonima
anonima = lambda x, y: x + y # definisco prima le variabili x e y e poi : che espressione voglio svolgere
print(type(anonima)) # tipo function
# le funzioni anonime sono utili quando hai bisogno di una funzione semplice per un breve periodo e non vuoi definirla formalmente con la parola chiave def.
# Sono spesso utilizzate come argomenti per funzioni di ordine superiore come map(), filter() e sorted()

# utilizzo di una funzione anonima
print(anonima(2, 5))
print(anonima("ciao", "mondo"))
