# definizione di una classe per modellazione oggetti Smartphone
class Smartphone:

    # attributo di classe -> raggruppamento oggetti Smartphone
    catalogo = [] #lista vuota pronta per ospitare oggetti di tipo smartphone; attributi istanza - caratteristiche Smartphone; ogni smartphone ha un catalogo a cui interno c'è lui e altri smartphone - NON VA BENE; se io definisco catalogo dentro __init__, ogni smartphone avrebbe un suo catalogo in cui è presente sè stesso e basta; qui catalogo è al di fuori quindi VA BENE

    # classe vuole maiuscola iniziale e il resto delle lettere minuscole; hanno sempre nomi al singolare;
    # metodo di inizializzazione -> serve per definire struttura degli oggetti e costruirli
    def __init__(self, marca=None, modello=None, dimensione_display=None, prezzo=None): #self: riferimento diretto all'oggetto che stiamo costruendo
        self.marca = marca # una delle caratteristiche che cotraddistingue l'oggetto è avere una marca; valorizza la caratteristica marca col valore che è depositato in def__init__
        self.modello = modello
        self.dimensione_display = dimensione_display
        self.prezzo = prezzo

    # metodi di istanza per esprimere le funzionalità di invio chiamata
    def invio_chiamata(self, numero): #possiamo aggiungere a nostra discrezione parametri come in questo caso il numero
        print(f"Sono un {self.marca} e chiamo il numero{numero}")

    # metodo di istanza -> funzionalità di invio messaggio
    def invio_messaggio(self, destinatario):
        print(f"Sono un {self.marca} ({self.modello}) e invio un messaggio a {destinatario}")

    # metodo di istanza -> funzionalità di rappresentazione testuale singola (invio chiamata e invio messaggio erano metodi nostri, questo no) - lo riscriviamo
    def __str__(self):
        return f"{self.marca} ({self.modello}) - display da {self.dimensione_display} pollici - prezzo {self.prezzo} Euro"
    #print smart_uno_due_tre a questo punto vengono in questo modo, ovvero in formato testuale appena delineato grazie a __str__
    #se voglio rendere testuali anche i cataloghi faccio così:

    # metodo di istanza -> funzionalità di rappresentazione testuale in struttura
    def __repr__(self):
        return f"{self.marca} ({self.modello}) - display da {self.dimensione_display} pollici - prezzo {self.prezzo} Euro"

    # metodo di classe -> popolamento catalogo # non è una cosa specifica di ogni smartphone ma della CLASSE smartphone
    @classmethod #decoratore definito da funzioni; corrisponde a una funzione di codice che viene richiamata e utilizzata tramite nome decoratore preceduto da @; servono a aggiungere funzionalità a metodi, attributi, funzioni ecc. Quando viene applicato a un metodo definito in una classe lo fa essere identificato non come metodo di istanza ma come metodo di classe (cls sta per class e ci consente di accedere alla classe)
    def popolamento_catalogo(cls, *args): #tupla args con gli smartphone creati (se mettessimo una variabile potremmo invocare un solo smartphone, così tutti)
        for smartphone in args:
            cls.catalogo.append(smartphone)


# SELEZIONE NON PARTE DELLA CLASSE SMARTPHONE
# dichiarazione e istanziazione di 3 variabili a cui assegnare 3 oggetti di tipo smartphone
smart_uno = Smartphone("NOKIA", "C-220", 5.57, 200.68)
#  verrà costruito un oggetto smartphone con questa struttura; le caratteristiche saranno valorizzate con queste caratteristiche e il tutto andrà a finire in una variabile di memoria che si chiama smart_uno
smart_due = Smartphone("LG", "A56", 6.6, 500.89)
smart_tre = Smartphone("MOTOROLA", "L246", 4.99, 300.15)

# stampa oggetti Smartphone
print(smart_uno, type(smart_uno))
print(smart_due, type(smart_due))
print(smart_tre, type(smart_tre))

# accesso in lettura agli attributi dei vari Smartphone
print(smart_uno.prezzo)
print(smart_due.marca)
print(smart_tre.dimensione_display)

# accesso in scrittura agli attributi dei vari Smartphone
smart_uno.prezzo = 300.55 # (modifica che ha cambiato definitivamente la caratteristica prezzo in memoria)
print(smart_uno.prezzo)

# invocazione metodi di istanza (azioni di ciascun Smartphone)
smart_uno.invio_chiamata("+ 39 123456789")
smart_due.invio_messaggio("Mario")

#aggiunta dei 3 Smartphone creati al catalogo
Smartphone.popolamento_catalogo(smart_uno, smart_due, smart_tre)
print(Smartphone.catalogo)
#nonostante abbia riscritto i 3 smartphone attraverso __str__ il print catalogo viene come prima; infatti il __str__ funziona solo se printo smart_uno / due / tre singolarmente
#se voglio renderlo uguale anche in struttura utilizzo il metodo __repr__

# dichiarazione e istanziazione di altri 2 Smartphone (senza conoscenza dei valori di alcuni attributi)
smart_quattro = Smartphone()
print(smart_quattro)
smart_quattro.prezzo = 500.78
print(smart_quattro)
smart_cinque = Smartphone(dimensione_display=6.45) #va a riempire il primo spazio disponibile se non metto niente; se specifico dimensione display invece lo mette
print(smart_cinque)