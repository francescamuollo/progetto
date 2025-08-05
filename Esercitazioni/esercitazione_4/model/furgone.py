from esercitazione_4.model.veicolo import Veicolo


class Furgone (Veicolo):

    def __init__(self, marca, modello, numero_targa, tariffa_giornaliera, portata, dimensioni):
        super().__init__(marca, modello, numero_targa, tariffa_giornaliera)
        self.portata = portata
        self.dimensioni = dimensioni

    def __repr__(self):
        return super().__repr__() + f"Portata: {self.portata} - Dimensioni: {self.dimensioni}"

