
class Post:

    def __init__(self, id=None, data_ora=None, contenuto=None, immagine=None, utente=None, commenti=None, like=None):
        self.id = id
        self.data_ora = data_ora.strftime("%Y-%m-%d %H:%M:%S")
        self.contenuto = contenuto
        self.immagine = immagine
        self.utente = utente
        self.commenti = commenti if commenti else []
        self.like = like if like else []

    def serializzazione_per_utente(self):
        return {
            "id": self.id,
            "data_ora": self.data_ora,
            "contenuto": self.contenuto,
            "numero_like": self.like
        }

    def serializzazione(self):
        return {
            "id": self.id,
            "data_ora": self.data_ora,
            "nickname": self.utente.nickname,
            "commenti": [commento.serializzazione_per_post() for commento in self.commenti]
        }