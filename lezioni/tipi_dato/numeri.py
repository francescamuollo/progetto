import math
intero_uno = 10 #literal #dichiarazione e istanziazione di variabili per numeri interi
print(intero_uno)
#non devo scriverlo tra doppi apici così faccio riferimento a un valore e non ad una stringa
#print non converte in stringa, ma recupera in questo caso il valore che trova registrato in memoria

print(intero_uno, type(intero_uno))

#altro modo (la prima è più veloce, questa non si usa quasi mai)
intero_due = int(12) #con costruttore di classe int
print(intero_due, type(intero_due))

#se voglio convertire invece una stringa ad un numero faccio così (se possibile altrimenti crash)
intero_tre = int("20")
print(intero_tre, type(intero_tre))

#voglio creare un numero intero pari a zero
intero_quattro = int()
print(intero_quattro, type(intero_quattro))

#dichiarazione e istanziazione di variabili per numeri decimali (separati da punto e non da virgola)
decimale_uno = 10.25 #literal
print(decimale_uno, type(decimale_uno))
decimale_due = float(13.67) #con costruttore di classe float
print(decimale_due, type(decimale_due))
decimale_tre = float("67.88") #trasformazione stringa -> decimale (se possibile altrimenti crash)
print(decimale_tre, type(decimale_tre))
decimale_quattro = float()
print(decimale_quattro, type(decimale_quattro))

#utilizzo operatori + - * tra interi e decimali
risultato_somma = intero_uno + decimale_uno
print(risultato_somma, type(risultato_somma)) #tipo float in quanto parte decimale

#utilizzo operatore / (divisione naturale)
risultato_divisione = intero_due / intero_tre
print(risultato_divisione, type (risultato_divisione))

#utilizzo operatore // (divisione intera) tra interi
risultato_divisione_intera = intero_due // intero_tre
print(risultato_divisione_intera, type (risultato_divisione_intera))

#utilizzo operatore di divisione intera tra decimali
risultato_divisione_intera_decimali = decimale_due // decimale_uno
print(risultato_divisione_intera_decimali, type (risultato_divisione_intera_decimali))
#in questo caso la parte decimale è troncata ma il tipo è float

# utilizzo dell'operatore % (resto o modulo)
print(5 % 2, type (5 % 2))

# utilizzo operatore ** (elevazione a potenza)
print(5 ** 2)

# ordine precedenza operatori aritmetici
print(5 + 2 * 2) #prima la moltiplicazione e poi l'addizione

print((5+2)*2) # ottengo 14

# arrotondamento/troncamento valori decimali
print(round(10.123456)) #dando solo un numero leva tutti i decimali arrotondando per difetto/eccesso
print(round(10.7456)) # qui arrotonda per eccesso
print(round(10.5)) # arrotondamento .5 per difetto se l'intero è pari; per eccesso se l'intero è dispari

# il round però solitamente è utilizzato con due cifre, indicando la cifra su cui deve essere fatto l'arrotondamento
print(round(10.123456, 2)) # arrotondamento su cifra decimale successiva a quella indicata
print(math.ceil(10.123456)) #arrotondamento per eccesso a numero intero dopo aver importato import math
print(math.floor(10.678934)) #arrotondamento per difetto a numero intero

# i numeri sono oggetti immutabili
numero = 10
print(numero, id(numero))
#id è un numero di targa che permette a python di gestire ciò che viene messo in memoria
numero = numero + 12
print(numero, id(numero))