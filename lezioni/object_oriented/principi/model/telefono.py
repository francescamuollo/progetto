from abc import ABC, abstractmethod

# definizione superclasse astratta Telefono; CARATTERISTICHE CLASSE ASTRATTA:
# 1. Non si possono creare oggetti di questo tipo
# 2. Si possono definire metodi astratti
# 3. Diventa un modello generale di aggregazione
class Telefono(ABC):

    # metodo di inizializzazione
    def __init__(self, durata_batteria):
        self.durata_batteria = durata_batteria

    # metodo di istanza concreto per funzionalità con logica comune a smartphone e cordless
    def invio_chiamata(self, numero):
        print(f"{self} - invio chiamata a {numero}")

    # metodo di istanza astratto per funzionalità importante con logica differente tra smartphone e cordless
    @abstractmethod
    def connessione(self):
        pass

    # override del metodo di rappresentazione testuale per riscrittura completa
    def __repr__(self):
        return f"Linea Telefoni - Durata Batteria: {self.durata_batteria}"
