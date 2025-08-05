import os

# capire dove lavora lo script in esecuzione
print(os.getcwd()) #cwd: directory in cui lavora lo script; quindi questa funzione ritorna il percorso assoluto della directory di lavoro script
print(os.listdir()) # ritorna una lista con altri nomi file e directory presenti nella directory corrente di lavoro

# risalita di 3 livelli
os.chdir("../../")
print(os.getcwd())
print(os.listdir()) #file sulla directory in cui mi sono spostata, in questo caso risalendo di 3 livelli mi trovo su Users\david

# ingresso in una directory specifica
 #percorso relativo: dalla posizione in cui sono mi sposto senza calcolare dalla radice (user david desktop ecc)
os.chdir("DOC")
print(os.getcwd())
print(os.listdir())

# ispezionamento contenuto completo directory di lavoro
for cartella, sottocartelle, files in os.walk(os.getcwd()):
    print(f"Analizzando la cartella {cartella}, troviamo le sottocartelle {sottocartelle} e i files {files}")
    