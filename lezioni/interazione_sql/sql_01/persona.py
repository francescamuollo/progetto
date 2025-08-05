# classe di modellazione oggetto logico Persona (interazione con tabella persone su sql)
class Persona:

    # metodo di inizializzazione
    def __init__(self, id=None, nome=None, cognome=None, eta=None): # i parametri dovrebbero avere valori di default così possiamo costruire oggetti di tipo persona in qualsiasi modo (es quando siamo in fase registrazione l'id non lo abbiamo, viene generato automaticamente quando viene inserito il record)
        self.id = id
        self.nome = nome
        self.cognome = cognome
        self.eta = eta

    # metodo di rappresentazione testuale
    def __repr__(self):
        return f"Persona - id: {self.id} - {self.nome} {self.cognome} di anni {self.eta}"
