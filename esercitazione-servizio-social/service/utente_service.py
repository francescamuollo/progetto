from model.utente import Utente
from repository.repository import Repository
from model.post import Post

class UtenteService:

    def __init__(self):
        self.repository = Repository()

    def elenco_utenti(self):
        sql = "SELECT * FROM utenti"
        ottenuto_db = self.repository.recupero_multiplo(sql)
        if isinstance(ottenuto_db, str):
            return{"codice": 500, "messaggio":ottenuto_db}, 500
        sql_post = "SELECT * FROM post_pubblicati JOIN utenti ON post_pubblicati.id_utente=utenti.id"
        ottenuto_db_post = self.repository.recupero_multiplo(sql_post)
        if isinstance(ottenuto_db_post,str):
            return {"codice": 500, "messaggio": ottenuto_db_post}, 500
        sql_like = ("SELECT * FROM like_apposti JOIN post_pubblicati ON like_apposti.id_post=post_pubblicati.id")
        ottenuto_db_like = self.repository.recupero_multiplo(sql_like)
        utenti = []
        for record in ottenuto_db:
            utente = Utente(id=record[0], data_iscrizione=record[1], nome=record[2], cognome=record[3], mail=record[4], nickname=record[5],
                            password=record[6], immagine_profilo=record[7], tipo_profilo=record[8], auth_token=record[9])
            for record_post in ottenuto_db_post:
                if utente.id == record_post[4]:
                    post = Post(id=record_post[0], data_ora=record_post[1], contenuto=record[2], immagine=record_post[3])
                    counter = 0
                    for like in ottenuto_db_like:
                        if post.id == like[1]:
                            counter += 1
                        post.like = counter
                        utente.post.append(post)
            utenti.append(utente)
        return [Utente(*record).serializzazione() for record in ottenuto_db], 200
