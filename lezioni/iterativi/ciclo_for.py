# dobbiamo stampare 10 volte la frase "Hello World" tenendo il conteggio delle iterazioni
for contatore in range(10): # 0-9
    print(f"Hello World -> a questo giro, contatore vale {contatore}")

print("**************************************************************************") #per separare i due cicli

# dobbiamo stampare 10 volte la frase "Hello World" tenendo il conteggio delle iterazioni (1-10)
for contatore in range(1, 11): # 1-10
    print(f"Hello World -> a questo giro, contatore vale {contatore}")

print("**************************************************************************")

# iteriamo gli elementi di una lista per stamparli
lista = ["uno", "due", "tre", "quattro"]
for elemento in lista:
    print(elemento)

print("**************************************************************************")

# iteriamo gli elementi di una lista per stampare solo quelli con indice pari
for indice in range(0, len(lista), 2): #(start, stop, step)
    print(lista[indice])

print("**************************************************************************")

# iteriamo gli elementi di una lista dall'ultimo al primo (iterazione inversa)
for indice in range(len(lista) -1, -1, -1): #range vuole le tonde
    print(lista[indice])

print("**************************************************************************")

# iteriamo gli elementi di una lista dall'ultimo al primo (iterazione inversa) con slicing lista
for elemento in lista[::-1]: #:: sarebbe da inizio a fine #slicing su lista - quadre
    print(elemento)
print(lista) # no alterazione struttura lista

print("**************************************************************************")

# abbiamo una lista di numeri e li vogliamo stampare ma se nella lista troviamo il numero 5 fermiamo il ciclo
numeri = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for numero in numeri:
    if numero == 5:
        break #dopo break esegue l'istruzione fuori dal ciclo (ultimo print)
    print(numero) # se la condizione == 5 è falsa questa riga viene eseguita
else:
    print("Il ciclo ha terminato il suo lavoro") #eseguita solo se la clausola di break non è invocata; questo print si trova nel ciclo for
print("Fine Programma") #se break esce dal ciclo for eseguendo questo print

# abbiamo una lista di numeri e li vogliamo stampare tutti tranne il numero 5
for numero in numeri:
    if numero == 5:
        continue #salta il 5 e continua il ciclo fino alla fine
    print(numero)

