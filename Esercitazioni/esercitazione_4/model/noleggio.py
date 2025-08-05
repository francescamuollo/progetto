from datetime import datetime


class Noleggio:

    noleggi = []

    def __init__(self, data_inizio, data_fine, veicolo, cliente):
        self.data_inizio = datetime.strptime(data_inizio, "%d-%m-%Y").date()
        self.data_fine = datetime.strptime(data_fine, "%d-%m-%Y").date()
        self.veicolo = veicolo
        self.cliente = cliente
        self.importo_totale = self.calcola_importo()

    def calcola_importo(self):
        differenza_giorni = (self.data_fine - self.data_inizio).days
        importo_totale = differenza_giorni * self.veicolo.tariffa_giornaliera
        return round(importo_totale, 2)

    def __repr__(self):
        return (f"Noleggio dal {self.data_inizio.strftime('%d-%m-%Y')} al {self.data_fine.strftime('%d-%m-%Y')}\n"
                f"Veicolo {self.veicolo}\nCliente {self.cliente}\nImporto totale:{self.importo_totale}")

    @classmethod
    def popolamento_noleggi(cls, *args):
        for noleggio in args:
            cls.noleggi.append(noleggio)

