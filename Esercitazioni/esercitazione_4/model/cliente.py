

class Cliente:

    clienti = []
    def __init__(self, nome, cognome, numero_patente):
        self.nome = nome
        self.cognome = cognome
        self.numero_patente = numero_patente

    def __repr__(self):
        return f"Cliente: {self.nome} {self.cognome}\nNumero patente: {self.numero_patente}"

    @classmethod
    def popolamento_clienti(cls, *args):
        for cliente in args:
            cls.clienti.append(cliente)
