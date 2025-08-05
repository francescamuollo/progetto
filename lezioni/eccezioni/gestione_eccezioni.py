def divisione(a, b):
    try:
        print(int(a) / int(b))
    except ValueError as v: #oggetto di tipo valueerror e viene lanciato; v variabile/etichetta
        print(v)
    #non convertiamo ciao in stringa; ma il programma si avvia, viene printato quello che esce in rosso quando ci sono problemi e poi c'è la fine del programma e un exit con codice 0
    except ZeroDivisionError as z: #gestisce l'errore della divisione per 0
        print(z)
# Quando usi as v (o as z), stai catturando l'oggetto eccezione effettivo e assegnandolo a quella variabile. Questo oggetto contiene informazioni dettagliate sull'errore, incluso il messaggio di errore predefinito.
# Pertanto, se vuoi visualizzare il messaggio di errore originale fornito da Python, devi usare print(v) (o print(z)).

# metodo più veloce:
def divisione_due(a, b):
    try:
        print(int(a) / int(b))
    except (ValueError, ZeroDivisionError) as e:
        print("valori non corretti") if isinstance(e, ValueError) else print("Divisione per zero impossibile")
    #non convertiamo ciao in stringa; ma il programma si avvia, viene printato quello che esce in rosso quando ci sono problemi e poi c'è la fine del programma e un exit con codice 0
    #In Python, isinstance() è una funzione built-in che viene utilizzata per verificare se un oggetto appartiene a una determinata classe o a un tipo di dati. In termini più semplici, ti permette di controllare se "un oggetto è un'istanza di una classe". #
    # La sintassi di base è: isinstance(oggetto, classe_o_tipo)

def divisione_tre(a, b):
    try:
        print(int(a) / int(b))
    except (ValueError, ZeroDivisionError) as e:
        print("valori non corretti") if isinstance(e, ValueError) else print("Divisione per zero impossibile")
    finally: #istruzione eseguite in ogni caso
        print("Questa istruzione viene eseguita comunque")

def divisione_quattro(a, b):
    try:
        print(int(a) / int(b))
    except (ValueError, ZeroDivisionError) as e:
        print("valori non corretti") if isinstance(e, ValueError) else print("Divisione per zero impossibile")
    else:
        print("Tutto è andato per il meglio")
    finally:
        print("Questa istruzione viene eseguita comunque")




# invocazioni funzioni
print("Avvio Programma")

# divisione("5", "ciao")

divisione_quattro(4, "ciao")

print("Fine Programma")