# definizione di una funzione di pura esecuzione (che non restituisce nulla ma esegue una o più istruzioni)
def stampa_saluto():
    print("Ciao a tutti")

# definizione di una funzione che restituisce un valore (un oggetto)
def torna_saluto():
    return "Ciao a tutti" # dopo il return la funzione si chiude; se invoco torna_saluto non appare niente in console perchè non ho printato

# definizione di una funzione che accetta un parametro ed esegue un'istruzione
def salutami (nome):
    print(f"Ciao {nome}")

# definizione di una funzione che accetta due parametri e ritorna un valore
def concatena(a, b):
    return a + b

# definizione di una funzione che accetta due parametri e ritorna un valore
def concatena_due(a, b):
    return str(a) + str(b) #anche con due numeri interi non da la somma

# definizione di una funzione che accetta 3 parametri di cui uno facoltativo e ritorna un valore
def somma(a, b, c=0):
    return a + b + c

# definizione di una funzione che accetta due parametri e ritorna un valore
def concatena_tre(a, b):
    return a + str(b)

# definizione di una funzione che accetta 3 parametri (tutti facoltativi) e ritorna un valore
def somma_due(a=0, b=0, c=0):
    return a + b + c

# definizione di una funzione che accetta n parametri ed esegue un'istruzione
def itera(*args): #args è per convenzione, è l'asterisco che è obbligatorio (parametri posizionali = più usata di kwargs)
    print(args, type(args))
    for elemento in args:
        print(elemento)

# definizione di una funzione che accetta n parametri nominali ed esegue un'istruzione
def stampa(**kwargs):
    print(kwargs, type(kwargs)) #parametri nominali (meno usata)

# INVOCAZIONE FUNZIONI
# stampa_saluto() #dobbiamo rispettare i parametri, in questo caso non ci sono quindi devo lasciare () vuote
# saluto = torna_saluto()
# print(saluto)
# print(torna_saluto()) #si può fare anche così e viene lo stesso risultato
# salutami("Davide")
# print(concatena("ciao", "mondo"))
# print(concatena(2, 5)) # dovrebbe chiamarsi somma e non concatena - problema di python come linguaggio non tipizzato
# print(concatena("ciao", 5)) #errore perchè non si concatenano stringhe con interi
# print(concatena_due("ciao", 5))
# print(concatena_due(3, 5)) # non fa la somma ma concatena 3+5 = 35
# print(somma(2, 6, 7))
# print(somma(2, 6)) #posso usare solo parametri a e b se nella def della somma metto c=0; in questo modo se non lo invoco fa la somma dei primi due, altrimenti somma tutti e tre
# regole: =0 si può dare solo agli ultimi, se si da anche al primo bisogna darlo a tutti: es a, b=0, c=0 OK; a=0, b, c=0 NON VA BENE
# print(concatena_tre("ciao", 10))
# print(concatena_tre(10, "ciao")) #errore perchè stiamo usando un operatore più tra un intero e una stringa; prima invece il numero era convertito in stringa dal costruttore
# print(concatena_tre(b=10, a="ciao")) #con a e b passo argomenti per nome quindi cambia la posizione; quindi o rispetto l'ordine o uso il nominale
# print(somma_due(b=67, c=56)) #se voglio valorizzare b e c uso variabili nominali, altrimenti avendo a,b,c tutti e tre facoltativi valorizzerebbe a e b
# itera(1, 4, 6, 7)
# itera("ciao", "mondo")
stampa(nome="Mario", cognome="Rossi")
