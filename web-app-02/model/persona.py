# definizione della classe di modellazione dell'oggetto logico Persona (sto creando una classe che ricalchi la struttura del db su xampp 'persone'
class Persona:

    # metodo di inizializzazione
    def __init__(self, id=None, nome=None, cognome=None, eta=None):
        self.id = id
        self.nome = nome
        self.cognome = cognome
        self.eta = eta
