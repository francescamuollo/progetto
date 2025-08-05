from esercitazione_4.model.veicolo import Veicolo


class Autovettura(Veicolo):

    def __init__(self, marca, modello, numero_targa, tariffa_giornaliera, numero_porte, tipo_cambio):
        super().__init__(marca, modello, numero_targa, tariffa_giornaliera)
        self.numero_porte = numero_porte
        self.tipo_cambio = tipo_cambio

    def __repr__(self):
        return super().__repr__() + f"Numero porte: {self.numero_porte} - Tipo cambio: {self.tipo_cambio}"

