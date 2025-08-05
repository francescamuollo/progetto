# dichiarazione e istanziazione dizionario
# diz_uno = {1:2, 2:"ciao", "ciao":[1,2,3,4], (1,2,3): True, [1,2]: "mondo"} #le chiavi a cui vengono associati i valori devono essere immutabili, quindi la lista come chiave non va bene (ma come valore associato sì)
diz_due = {1:2, 2:"ciao", "ciao":[1,2,3,4], (1,2,3): True, 1: "mondo"} #le chiavi possono essere duplicate ma non ha senso, infatti lo sottolinea perchè è come se ci avvisasse
print(diz_due, type(diz_due)) #infatti col print ha accorpato le due chiavi 1 sovrascrivendo mondo a due, quindi ora ha due elementi
diz_tre = dict(nome="Mario", cognome="Rossi") #col costruttore si usa l'uguale
print(diz_tre, type(diz_tre))
diz_quattro = {}
diz_cinque = dict()
print(type(diz_quattro), type(diz_cinque))

#accesso ai singoli elementi
print(diz_due["ciao"])

#unpackaging sui dizionari
a, b, c, d = diz_due
print(a, b, c, d)

#manipolazione dizionari
diz_due[4] = "nuovo elemento" #AGGIUNTA tra quadre no indice ma chiave associativa
print(diz_due)
diz_due[4] = "nuovo elemento modificato" #MODIFICA sovrascrive il precedente
print(diz_due)
print(diz_due.pop(4)) #rimozione elemento la cui chiave associativa è 4
print(diz_due)
print(diz_due.pop(4, "elemento non trovato"))

# ispezione dizionari
print(len(diz_due))
print(diz_due.items()) #distingue le coppie chiave - valore in liste di tuple
print(diz_due.keys()) #ritorna solo le chiavi del dizionario sotto forma di lista
print(diz_due.values()) #ritorna una lista con tutti i valori
