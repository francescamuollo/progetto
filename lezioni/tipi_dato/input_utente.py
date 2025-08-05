# acquisizione input utente e stoccaggio (in memoria) di questi valori in variabili
nome = input("Digita il tuo nome >>>")
cognome = input("Digita il tuo cognome >>>")
eta = input("Digita la tua età >>>") #la funzione input ritorna sempre una stringa

# analisi dei dati ricevuti
print(nome, type(nome))
print(cognome, type(cognome))
print(eta, type(eta))

# conversione input età in valore numerico (poichè la funzione restituisce sempre un tipo stringa)
eta = int(eta)
print(eta, type(eta))

#output utente
print(f"Ti chiami {nome} {cognome} ed hai {eta} anni")
#print("Ti chiami " + nome + " " + cognome + " ed hai " + eta + " anni ") commentato (brutto e da errore)
