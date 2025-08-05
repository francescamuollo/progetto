import os
import shutil

# creazione di una directory nella directory di lavoro corrente
os.makedirs("cartella", exist_ok=True) # si è creata una cartella nella directory utilizzo_file; previene l'errore se si fa print 2 volte (se la cartella esiste già da errore a meno che non si inserisca exist_ok=True)

# creazione di una struttura di directory annidata
os.makedirs("cartella2/sottocartella", exist_ok=True) # cartella 2 contiene sottocartella

# creazione di un file in sottodirectory "sottocartella"
open("cartella2/sottocartella/file.txt", "w") #open di default opera in lettura quindi dobbiamo passare il parametro w (write)

# rinomina directory
# os.rename("cartella", "nuova_cartella")

# copia di singoli elementi o intere strutture
# shutil.copytree("cartella2", "copia")

# metodi di interrogazione
print(os.path.exists("copia"))
print(os.path.isdir("nuova_cartella")) #ritorna true se l'elemento è una directory
print(os.path.isfile("cartella2/sottocartella/file.txt"))

# cancellazione di file, directory e strutture
# os.remove("copia/sottocartella/file.txt") # è stato cancellato il file.txt
# os.rmdir("nuova_cartella") # rimozione directory vuota
# os.rmdir("copia") # non ce lo fa fare perchè la rimozione di una directory non vuota non è possibile con questa funzione
# os.removedirs("copia/sottocartella") #elimina copia e sottocartella; rimozione struttura directory SENZA FILE (con i file si genera un problema)
shutil.rmtree("cartella2") # questa funzione elimina tutto a prescindere dal contenuto
