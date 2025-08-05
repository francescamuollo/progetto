# funzione per scrivere testo su un file che verrà creato

def scrivi_su_file(testo):
    file = None
    try:
        file = open("file.txt", "w") # apertura stream (flusso di informazioni) in modalità sovrascrittura
        file.write(testo)
    except Exception as e: # in modo da considerare TUTTE le problematiche
        print(e)
    finally:
        if file:
            file.close()


# funzione per aggiungere testo a un file che verrà creato (quella di prima era sovrascrittura)
def aggiungi_a_file(testo):
    file = None #rende la variabile visibile in tutti i rami del try except
    try:
        file = open("file2.txt", "a") # apertura stream (flusso di informazioni) in modalità APPEND - se il file esiste non lo crea, se non esiste LO CREA (file2txt)
        file.write(testo)
    except Exception as e: # in modo da considerare TUTTE le problematiche
        print(e)
    finally:
        if file:
            file.close()


# funzione per scrivere testo su un file con gestione automatica della chiusura
def scrivi_e_chiudi(testo):
    try:
        with open("file3.txt", "x") as file: # apertura stream (modalità protetta)
            file.write(testo)
    except Exception as e:
        print(e)

# invocazione funzioni
# scrivi_su_file("1^ riga di testo")
# INVOCAZIONE FUNZIONI
#  aggiungi_a_file("2^ riga di testo") # se cambio ciò che è dentro alle parentesi non viene sovrascritto ma viene aggiunto
scrivi_e_chiudi("2^ riga di testo") # se lo rerunno da errore (gestito) perchè evita sovrascritture

