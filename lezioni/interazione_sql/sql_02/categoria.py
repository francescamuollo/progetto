class Categoria:

    # metodo di inizializzazione
    def __init__(self, id=None, descrizione=None, articoli=None):
        self.id = id
        self.descrizione = descrizione
        self.articoli = articoli # lista di oggetti articolo per una gestione di relazione uno a molti (1:n)

    # metodo di rappresentazione testuale
    def __repr__(self):
        return f"Categoria - id: {self.id} - descrizione: {self.descrizione}"

    # metodo di rappresentazione testuale specifico per inclusione in Articolo
    def stampa_per_articolo(self):
        return self.descrizione