from datetime import datetime #ci mette a disposizione un metodo che converte una stringa in una data secondo un certo schema, pattern che deve essere rispettato

# definizione classe di modellazione oggetto Prenotazione
# mediante pattern di composizione -> Prenotazione ha un Cliente e ha una Camera
class Prenotazione:

    # metodo di inizializzazione
    def __init__(self, data_arrivo, data_partenza, cliente, camera):
        self.data_arrivo = datetime.strptime(data_arrivo, "%d-%m-%Y").date()
        self.data_partenza = datetime.strptime(data_partenza, "%d-%m-%Y").date()
        self.cliente = cliente
        self.camera = camera
        self.importo = self.calcolo_importo() #0 # non arriva quando si crea la prenotazione, arriva dopo

    # metodo di istanza per logica di calcolo importo
    def calcolo_importo(self):
        differenza_notti = (self.data_partenza - self.data_arrivo).days #.days produce il risultato in giorni
        importo = differenza_notti * self.camera.tariffa_notte #sfrutto relazione con camera per accedere ad una caratteristica di camera
        return round(importo, 2) #arrotondo importo a 2 decimali

    def __repr__(self):
        return (f"Prenotazione dal: {self.data_arrivo.strftime('%d-%m-%Y')} al: "
                f"{self.data_partenza.strftime('%d-%m-%Y')}\n{self.camera}\n{self.cliente}\n"
                f"Totale soggiorno: {self.importo} Euro")

