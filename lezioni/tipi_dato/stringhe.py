# dichiarazione e istanziazione variabili per stringhe (sequenze di caratteri)
stringa_uno = "Ciao Mondo" #literal
print(stringa_uno, type(stringa_uno))
stringa_due = str("Ciao Mondo") #mediante costruttore di classe str (stringa)
print(stringa_due, type(stringa_due))
stringa_tre = str(100.56) #è utile se vogliamo convertire un valore a stringa, come in questo caso (numero senza apici)
print(stringa_tre, type(stringa_tre))
stringa_cinque = """
Sono una stringa
    Su più linee
 e supporto indentazione
"""
print(stringa_cinque)

#stringa formattata
numero = 20
stringa_sei = "Il valore della variabile numero è " #negli altri linguaggi si dovrebbe fare + numero, qui invece dà errore
stringa_sei = f"Il valore della variabile numero è {numero}" #funziona anche con i tre apici e indentazione su più righe
print(stringa_sei)

# stringa con valutazione di espressioni matematiche
print(eval("15 * (4-2) ** 2 + 1")) #se printo senza eval mi printerebbe esattamente ciò che è nelle parentesi; con eval mi dà il risultato

# operatori utilizzati sulle stringhe
stringa_sette = "Ciao"
stringa_otto = "Mondo"
print(stringa_sette + stringa_otto) # prima modalità
stringa_nove = f"{stringa_sette} {stringa_otto}" #seconda modalità
print(stringa_nove)
print(stringa_sette*3)

#alcuni metodi e funzioni utilizzabili sulle stringhe
print(len(stringa_uno)) #ritorna il numero di caratteri da cui è composta una stringa (compreso spazio vuoto)
print(stringa_uno.find("i")) #è la posizione che occupa la prima stringa 'i' nella stringa ciao mondo (c è zero)
print(f"L'indice della prima i nella stringa è {stringa_uno.find("i")}")
stringa_uno.replace("o", "*") #sostituire le o piccole con asterisco
print(stringa_uno) #non succede niente, perchè come sono immutabili i numeri sono immutabili anche le stringhe
stringa_uno = stringa_uno.replace("o", "*") #in questo caso va bene perchè ho assegnato alla variabile stringa uno un nuovo valore
print(stringa_uno)

#slicing su stringhe
stringa_lunga = "supercalifragilistichespiralidoso"
print(stringa_lunga[2:9]) #stampa una parte della stringa tra indice 2 (compreso) e indice 9 (escluso)
print(stringa_lunga[3:]) #stampa una parte della stringa tra indice 3 (compreso) e fine naturale della stringa stessa
print(stringa_lunga[:10]) #stampa una parte della stringa tra inizio naturale e carattere 10 (escluso)
print(stringa_lunga[3]) #stampa il valore che si trova in posizione 3 (o in un determinato indice) della stringa
print(stringa_lunga[-4:]) #conto dall'ultimo carattere (per convenzione è -1) fino all'indice che voglio
print(stringa_lunga[::2]) #con :: sto dicendo 'dall'inizio naturale alla fine naturale' e il 2 invece 'vai avanti di due alla volta'
print(stringa_lunga[::-1]) #restituisce la stringa al contrario

