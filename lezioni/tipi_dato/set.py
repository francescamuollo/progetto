# dichiarazione e istanziazione di un set
# set_uno = {1, "ciao", True, (1,2,3), [1,2,3]} #commentato perchè i set non possono contenere elementi mutabili (numeri, stringhe, valori booleani e le tuple sono immutabili; ma LE LISTE NO)
set_due = {1, "ciao", True, (1,2,3)}
print(set_due, type(set_due)) #crea un ordinamento diverso da quello dato (a caso; True non lo ha aggiunto perchè ha valore 1 e lo ha visto come duplicato)
set_tre = set([1, 3, 3, 4, 4, 2])
print(set_tre, type(set_tre)) #in questo caso toglie i duplicati
set_vuoto_uno = set() # con costruttore crea un set vuoto
print(set_vuoto_uno, type(set))
set_vuoto_due = {} # no literal per set vuoto (si crea un oggetto dict)
print(set_vuoto_due, type(set_vuoto_due))

# aggiunte e rimozioni elementi set
set_vuoto_uno.add(34)
print(set_vuoto_uno)
set_due.add("ciao")
print(set_due)
set_due.remove(1)
print(set_due)
# set_due.remove(1) commentato in quanto causa errore (elemento non presente)
