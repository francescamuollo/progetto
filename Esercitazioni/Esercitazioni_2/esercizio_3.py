import random
tabella = []
for indice in range(2):
    tabella_righe = []
    for colonne in range(3):
        numero_casuale = random.randint(50, 100)
        tabella_righe.append(numero_casuale)
    tabella.append(tabella_righe)

# Stampa in formato tabellare
for indice in tabella:
    for cella in indice:
        print("{:>4}".format(cella), end=" ")
    print() 


