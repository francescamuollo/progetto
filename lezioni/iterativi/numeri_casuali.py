"""
Partire da una lista vuota e popolarla con 10 valori numerici interi (pseudo)casuali
- 1^ lista dove ci potranno essere dei duplicati
- 2^ lista senza duplicati
"""
import random

# lista vuota che ospiterà i numeri casuali
lista = []

# ciclo di popolamento
for contatore in range (10): # si può anche scrivere for _ in range(10):
    casuale = random.randint(1, 10) #randint genera valore numerico intero in un range che andiamo a definire noi; sia minimo che massimo sono compresi (a differenza di range)
    lista.append(casuale)

# stampa lista popolata
print(lista)

# pulizia lista
lista.clear() # svuota la lista

# ciclo di popolamento (senza duplicati)
while len(lista) < 10: #ciclo eseguito finchè la lista non contiene 10 elementi
    casuale = random.randint(1, 10) #genera un numero intero casuale compreso tra 1 e 10
    if casuale in lista:
        continue #se il numero è già presente nella lista ricomincia il ciclo senza fare lista.append
    lista.append(casuale) #se il numero non è presente allora fa lista.append

# stampa della lista popolata senza valori duplicati
print(lista)