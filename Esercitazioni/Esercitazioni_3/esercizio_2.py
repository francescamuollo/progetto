class Orologio:
    def __init__(self):
        """Inizializza l'orologio con ore, minuti e secondi a zero."""
        self.ore = 0
        self.minuti = 0
        self.secondi = 0

    def __str__(self):
        """Rappresenta l'orologio nel formato 'ore:minuti:secondi'."""
        return f"{self.ore:02}:{self.minuti:02}:{self.secondi:02}"

    def avvia(self):
        """Avvia l'orologio incrementando i secondi."""
        while True:
            # Mostra l'orario attuale
            print(self)

            # Aspetta un secondo per simulare il passaggio del tempo
            import time
            time.sleep(1)  # Pausa di 1 secondo

            # Incrementa i secondi
            self.secondi += 1

            # Se i secondi raggiungono 60, resetta a 0 e incrementa i minuti
            if self.secondi == 60:
                self.secondi = 0
                self.minuti += 1

            # Se i minuti raggiungono 60, resetta a 0 e incrementa le ore
            if self.minuti == 60:
                self.minuti = 0
                self.ore += 1

            # Se le ore raggiungono 24, resetta a 0 (simulando un nuovo giorno)
            if self.ore == 24:
                self.ore = 0


# Funzione per testare l'orologio
def test_orologio():
    orologio = Orologio()  # Crea un oggetto Orologio
    orologio.avvia()  # Avvia l'orologio