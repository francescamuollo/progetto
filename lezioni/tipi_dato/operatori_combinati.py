# dichiarazione e istanziazione di 2 variabili
numero = 10
stringa = "ciao"

#vogliamo aggiungere 5 al valore della variabile numero
numero = numero + 5 #versione prolissa
numero += 5 # versione ottimizzata
print(numero) #viene 20 perchè nella memoria della nostra applicazione abbiamo un primo oggetto intero in memoria; un altro che è il 15; e un ultimo che è 20

# vogliamo concatenare mondo al valore della variabile stringa
stringa = stringa + " mondo" #versione prolissa
print(stringa)
stringa += " mondo" #versione ottimizzata
print(stringa)
stringa += " mondo"
print (stringa)