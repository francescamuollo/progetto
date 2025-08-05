from object_oriented.full_oo.model.computer import Computer
from object_oriented.principi.model.dispositivo import Dispositivo


# definizione di una sottoclasse concreta Desktop
class Desktop(Computer, Dispositivo):
#computer è una classe astratta; avendo creato questa classe concreta bisogna implementare i metodi astratti

    # metodo di inizializzazione
    def __init__(self, sistema_operativo, monitor_incluso):
        super().__init__(sistema_operativo)
        self.monitor_incluso = monitor_incluso

    # tasto destro -> generate -> implements method; # override obbligatorio metodo astratto di superclasse Computer
    def sospensione_sistema(self):
        #pass al posto di pass:
        print("Seleziona SOSPENSIONE dal menu Start")

    # override obbligatorio metodo astratto di superclasse Dispositivo
    def inizializzazione_dispositivo(self):
        print("Collega alla presa di corrente e configura account")

    # override metodo di rappresentazione testuale da superclasse per integrazione logica
    def __repr__(self):
        return super().__repr__() + f"Tipo: Desktop - Monitor Incluso: {self.monitor_incluso}"






