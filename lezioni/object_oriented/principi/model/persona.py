# definizione della superclasse Persona
class Persona:

    # metodo di inizializzazione (attributi generici che vanno bene sia per studente che per lavoratore)
    def __init__(self, nome, cognome, eta):
        self.nome = nome
        self.cognome = cognome
        self.eta = eta

    # definizione metodo di istanza per funzionalità generiche che vadano bene per entrambe le categoria e logica comune
    def camminare(self):
        print(f"{self.nome} cammina")

    # metodo di istanza per funzionalità generica con una logica generica
    def fare_qualcosa(self):
        print(f"{self.cognome} sta facendo qualcosa")

    # riscrittura completa metodo di rappresentazione testuale di object #stiamo già sfruttando ereditarietà e polimorfismo
    def __repr__(self):
        return f"{self.nome} {self.cognome} - {self.eta} anni"

    # ora si va a lavorare su studente.py

