# definizione della classe di modellazione dell'oggetto logico Operazione
class Operazione:

    # metodo di inizializzazione
    def __init__(self, id=None, data=None, descrizione=None, importo=None):
        self.id = id
        self.data = data
        self.descrizione = descrizione
        self.importo = importo

