# dichiarazione e istanziazione di variabili per booleani
booleano_uno = True
booleano_due = False
print(booleano_uno)
print(booleano_due, type(booleano_due))

#analisi logiche di verità
print(bool(12), bool(0)) # True (tutti i numeri tranne lo 0) / False (numeri 0)
print(bool(" "), bool("")) #True (ogni stringa con almeno un carattere, anche lo spazio) / #False (stringhe vuote)
print(bool([])) #le [] identificano liste (raggruppamenti di qualsiasi genere di valori); se le quadre non hanno nulla è una lista vuota
print(bool([]), bool([1,2])) # False (strutture vuote) / True (strutture con almeno un elemento al loro interno)
print(bool(None)) # False valore booleano implicito di tutto ciò che è nullo

#operatori logici and e or
print(True and True) # True (tutte le sotto-espressioni devono essere vere)
print(True and False) #False (se una delle sotto-espressioni è falsa)
print(True or False) # True (o un'espressione o l'altra devono essere vere per far sì che l'intera sia considerata vera)
print(False or False) # False (l'unico modo per far uscire False è che tutte le sotto-espressioni siano false)

#espressioni con operatori di confronto
espressione_uno = 12 <= 10
print(espressione_uno, type(espressione_uno))
espressione_due = "ciao" == "ciao"
print(espressione_due, type(espressione_due))
espressione_tre = 10 != 10 and 1 < 3
print(espressione_tre, type(espressione_tre))
espressione_quattro = 10 != 10 or 1 < 3
print(espressione_quattro, type(espressione_quattro))

#operatore not (negazione)
espressione_cinque = not (10 == 10) #vanno le parentesi tonde perchè sennò unisce not 10 e poi lo confronta con 10
print(espressione_cinque)

# operatore di identità is per numeri
potenza_uno = 2 ** 2
potenza_due = 2 ** 2
print(potenza_uno == potenza_due) #operatore == controlla il valore
print(potenza_uno is potenza_due) #is è un operatore di identità e quindi controlla la locazione di memoria; dovrebbe dare False ma dà True; perchè?
#cambio l'operatore della potenza
potenza_uno = 2 ** 1000
potenza_due = 2 ** 1000
print(potenza_uno == potenza_due)
print(potenza_uno is potenza_due) #in questo caso da False; perchè con i numeri piccoli si usano number who (si usa lo stesso spazio di memoria per usarne di meno); se invece uso 1000 e non 2 la musica cambia perchè viene gestito da due spazi di memoria differenti
potenza_due = potenza_uno
print(potenza_uno is potenza_due) #in questo caso viene vero perchè ho assegnato il valore potenza due a potenza uno

# operatore di identità is per stringhe
stringa_uno = "a" * 20000
stringa_due = "a" * 20000
print (stringa_uno == stringa_due)
print (stringa_uno is stringa_due)
stringa_uno = stringa_due
print (stringa_uno is stringa_due)
