from abc import ABC, abstractmethod
# per importare metodi astratti si fa così

# definizione superclasse astratta Computer
class Computer(ABC):

    # metodo di inizializzazione
    def __init__(self, sistema_operativo):
        self.sistema_operativo = sistema_operativo

    # metodo di istanza concreto per funzionalità con logica comune a Desktop e Laptop
    def installazione_software(self, nome_software):
        print(f"Installazione di {nome_software} nel sistema operativo {self.sistema_operativo}")

    # metodo di istanza astratto per una funzionalità importante ma con logica diversa tra desktop e laptop
    @abstractmethod
    def sospensione_sistema(self):
        pass #non vogliamo dare istruzioni quindi mettiamo un pass (non fa niente quando viene invocato)
    # è un metodo astratto, crea un vincolo che c'è ma per ora non fa nulla
    # se lo qualifichi come metodo astratto non deve avere una logica quindi bisogna mettere PASS

    # override del metodo di rappresentazione testuale per riscrittura completa
    def __repr__(self):
        return f"Linea Computer - Sistema Operativo: {self.sistema_operativo}"

