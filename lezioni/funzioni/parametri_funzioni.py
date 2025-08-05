# funzione che riceve un oggetto immutabile (stringhe e/o numeri)
def modifica_immutabile(ricevuto):
    ricevuto = "Buonasera" #modifica limitata alla funzione stessa
    print(f"Nella funzione, ricevuto vale {ricevuto}")

# funzione che riceve un oggetto mutabile (ad esempio una lista)
def modifica_mutabile(ricevuto):
    ricevuto[1] = 50 #nella seconda posizione di questa lista andiamo a mettere 50
    print(f"Nella funzione la lista contiene {ricevuto}")

# INVOCAZIONE FUNZIONI
saluto = "Buongiorno"
print(f"Dopo istanziazione, saluto vale {saluto}") # Buongiorno
modifica_immutabile(saluto)
print(f"Dopo invocazione funzione, saluto vale {saluto}") #la modifica è limitata alla funzione perchè la stringa è un oggetto immutabile
# gestione mutabile
lista = [12, 10, 15, 78]
print(f"Dopo istanziazione la lista contiene {lista}")
modifica_mutabile(lista) #in questo caso rispetto a prima la modifica apportata è definitiva perchè stiamo trattando con un oggetto mutabile (lista); se non vogliamo modificare la lista originale dobbiamo creare una copia della lista e agire su quella
print(f"Dopo invocazione funzione la lista contiene {lista}")
