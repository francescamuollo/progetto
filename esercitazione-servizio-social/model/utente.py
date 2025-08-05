
# Relazioni tra utente e altre classi di modellazione: 1 a N

class Utente:

    def __init__(self, id=None, data_iscrizione=None, nome=None, cognome=None, mail=None, nickname=None,
                 password=None, immagine_profilo=None, tipo_profilo=None, auth_token=None, post=None):
        self.id = id
        self.data_iscrizione = data_iscrizione.strftime("%Y-%m-%d") if data_iscrizione else None
        self.nome = nome
        self.cognome = cognome
        self.mail = mail
        self.nickname = nickname
        self.password = password
        self.immagine_profilo = immagine_profilo
        self.tipo_profilo = tipo_profilo
        self.auth_token = auth_token
        self.post = post if post else []


    def serializzazione(self):
        return {
            "id": self.id,
            "data_iscrizione": self.data_iscrizione,
            "nome": self.nome,
            "cognome": self.cognome,
            "mail": self.mail,
            "nickname": self.nickname,
            "password": self.password,
            "post": [post.serializzazione_per_utente() for post in self.post]
        }
