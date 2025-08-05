class Coordinata:

    def __init__(self, id = None, latitudine = None, longitudine = None):
        self.id = id
        self.latitudine = latitudine
        self.longitudine = longitudine


# deserializzazione e serializzazione possono anche non essere fatte
    @classmethod
    def deserializzazione(cls,json):
        return cls(**json)

    def serializzazione(self):
        return self.__dict__