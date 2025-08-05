from model.commento import Commento
from model.post import Post
from model.utente import Utente
from repository.repository import Repository

class PostService:

    def __init__(self):
        self.repository = Repository()

    def elenco_post(self):
        sql = "SELECT * FROM post_pubblicati"
        ottenuto_db = self.repository.recupero_multiplo(sql)
        if isinstance(ottenuto_db, str):
            return{"codice": 500, "messaggio":ottenuto_db}, 500
        sql_post = "SELECT * FROM post_pubblicati JOIN utenti ON post_pubblicati.id_utente=utenti.id"
        ottenuto_db_post = self.repository.recupero_multiplo(sql_post)
        if isinstance(ottenuto_db_post,str):
            return {"codice": 500, "messaggio": ottenuto_db_post}, 500
        sql_commenti = ("SELECT * FROM commenti JOIN post_pubblicati ON commenti.id_post=post_pubblicati.id JOIN utenti ON commenti.id_utente=utenti.id")
        ottenuto_db_commenti = self.repository.recupero_multiplo(sql_commenti)
        posts = []
        for post in ottenuto_db:
            post = Post(id=post[0], data_ora=post[1])
            for record_post in ottenuto_db_post:
                if post.id == record_post[0]:
                    utente = Utente(nickname=record_post[10])
                    post.utente = utente
            for record_commento in ottenuto_db_commenti:
                if post.id == record_commento[0]:
                    utente_commentante = Utente(nickname=record_commento[15])
                    commento = Commento(id=record_commento[5], data_ora=record_commento[6], contenuto=record_commento[7], utente=record_commento[8])
                    post.commenti.append(commento)
            posts.append(post)
        return [post.serializzazione() for post in posts], 200


