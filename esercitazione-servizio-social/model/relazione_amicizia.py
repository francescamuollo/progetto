
class RelazioneAmicizia:

    def __init__(self, id=None, data_ora=None, stato=None, utente_richiedente=None, utente_richiesto=None):
        self.id = id
        self.data_ora = data_ora.strftime("%Y-%m-%d %H:%M:%S")
        self.stato = stato
        self.utente_richiedente = utente_richiedente
        self.utente_richiesto = utente_richiesto