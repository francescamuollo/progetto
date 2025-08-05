class Marca:

    def __init__(self, id=None, nome=None, autovetture=None):
        self.id = id
        self.nome = nome
        self.autovetture = autovetture if autovetture else [] # autovetture è una lista in cui ci sono tutti gli oggetti autovettura; metto l'if nella casistica in cui la lista sia ancora vuota (non popolata)

# metodo di deserializzazione (da json -> ad oggetto Cliente)
    @classmethod
    def deserializzazione(cls, json):
        return cls(**json)


# metodo di serializzazione per inclusione Marca nel json Autovettura
    def serializzazione_per_autovettura(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "autovetture": [auto.serializzazione_per_marca() for auto in self.autovetture]
        }
    # lasciamo perdere autovetture perchè in questo caso è solo una lista vuota; valorizzo solo id e nome

    # metodo di serializzazione (Marca -> json)
    def serializzazione(self):
        # return self.__dict__ # ritorna dizionario intrinseco dell'oggetto marca (dizionario compatibile col json) - Problema legato alla serializzazione
        return {
            "id": self.id,
            "nome": self.nome
        }

