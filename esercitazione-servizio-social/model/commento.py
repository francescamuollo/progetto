
class Commento:

    def __init__(self, id=None, data_ora=None, contenuto=None, post=None, utente=None):
        self.id = id
        self.data_ora = data_ora.strftime("%Y-%m-%d %H:%M:%S")
        self.contenuto = contenuto
        self.post = post
        self.utente = utente

    def serializzazione_per_post(self):
        return {
            "id": self.id,
            "data_ora": self.data_ora,
            "contenuto": self.contenuto,
            "nickname": self.utente.nickname
        }