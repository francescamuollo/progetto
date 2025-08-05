# funzione per leggere il contenuto di un file e ritornarlo come stringa
def leggi_file():
    try:
        with open("file2.txt", "r") as file: #mod read
            contenuto = file.read()
            print(type(contenuto))
            return contenuto
    except Exception as e:
        print(e)

# funzione per leggere il contenuto di un file e ritornarlo come lista
def leggi_file_due():
    try:
        with open("file2.txt", "r") as file: #mod read; possiamo anche non passare "r" perchè entra di default in mod lettura
            contenuto = file.readlines() # readlines ritorna lista
            print(type(contenuto))
            return contenuto
    except Exception as e:
        print(e)

# invocazione funzioni
print(leggi_file())
print(leggi_file_due())