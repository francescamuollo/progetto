# dichiarazione e istanziazione di liste vuote
lista_uno = [] # literal
print(lista_uno, type(lista_uno))
lista_due = list() #mediante costruttore di classe list
print(lista_due, type(lista_due))

# popolamento delle liste
lista_uno.append(10)
lista_uno.append(20)
print(lista_uno, len(lista_uno))
lista_uno.insert(1, 34) #indice uno vuoldire che l'ho fatto scalare di una posizione infatti non si inserisce per ultimo ma in seconda posizione
print(lista_uno, len(lista_uno))
lista_uno.insert(0, 23) #così ho messo indice zero così si mette in prima posizione
print(lista_uno)

#dichiarazione, istanziazione e popolamento
lista_tre = [3, 5, "ciao", False] # literal
lista_quattro = list((4, 10, "bello", 10)) #se uso costruttore list devo mettere gli elementi tra due parentesi tonde e non una - questa cosa si chiama tuple
print(lista_tre, len(lista_tre))
print(lista_quattro, len(lista_quattro))
lista_quattro.append(4 < 8)
print(lista_quattro, len(lista_quattro))

# accesso a elementi in una lista (in base a indice posizionale)
print(lista_tre[2]) # accesso a specifico indice
print(lista_tre[0]) # accesso al primo elemento
print(lista_tre[-1]) # accesso a ultimo elemento (errore se lista vuota)

# modifica di elementi presenti nella lista
lista_quattro[1] = True #non c'è riassegnazione, sto agendo direttamente sull'oggetto originale; nelle stringhe devo creare una cosa nuova invece, mentre qua no
print(lista_quattro)

# rimozione di elementi presenti in lista
lista_quattro.remove(10) # rimuove il valore indicato
print(lista_quattro)

# concatenazione liste
lista_uno += lista_tre
print(lista_uno)

# raddoppio degli elementi
lista_uno *= 2
print(lista_uno)

#operazioni di slicing
print(lista_uno[3:]) # da indice inizio compreso a fine naturale
print(lista_uno[:4]) # indice 4 escluso
print(lista_uno[2:5]) #da indice inizio compreso a indice fine escluso

# principali metodi di classe list
lista_uno.reverse() #questa modifica è permanente
print(lista_uno)
# lista_uno.sort() commentato per errore ordinamento su lista eterogenea (devono essere o tutte stringhe o tutti numeri)
# print(lista_uno)
lista_cinque = [45, 5, 78, 3]
lista_cinque.sort()
print(lista_cinque)
lista_sei = [45, 5, 78, 4]
lista_sei.sort(reverse=True)
print(lista_sei)

# rimozione di tutti gli elementi presenti
lista_sei.clear()
print(lista_sei, len(lista_sei))

# unpackaging sulle liste
lista_sette = ["ciao", True]
uno, due = lista_sette #processo inverso
print(uno, type(uno))
print(due, type(due))

# scomposizione di una stringa in una lista (in base ad un carattere separatore)
stringa = "uno,due,tre"
lista_otto = stringa.split(",")
print(lista_otto, len(lista_otto))
stringa = " ".join(lista_otto) #processo inverso
print(stringa)
stringa = "@".join(lista_otto) #questa funzione funziona solo con liste omogenee che presentano stringhe (non numeri)
print(stringa)
