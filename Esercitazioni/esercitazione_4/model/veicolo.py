

class Veicolo:

    veicoli = []

    def __init__(self, marca, modello, numero_targa, tariffa_giornaliera):
        self.marca = marca
        self.modello = modello
        self.numero_targa = numero_targa
        self.tariffa_giornaliera = tariffa_giornaliera

    def __repr__(self):
        return f"Marca: {self.marca} ({self.modello}) - Numero targa: {self.numero_targa} - Tariffa: {self.tariffa_giornaliera}"

    @classmethod
    def popolamento_veicoli(cls, *args):
        for veicolo in args:
            cls.veicoli.append(veicolo)


