from model.comune import Comune
from model.coordinata import Coordinata
from repository.repository import Repository

class ComuneService:

    def __init__(self):
        self.repository = Repository()

    def elenco_comuni(self):
        sql = 'SELECT * FROM comuni JOIN coordinate ON comuni.id_coordinata = coordinate.id'
        ottenuto_db = self.repository.recupero_multiplo(sql)
        if isinstance(ottenuto_db, str):
            return {'codice':500,'messaggio':ottenuto_db}, 500
        comuni = []
        for record in ottenuto_db:
            comune = Comune(
                id = record[0],
                nome = record[1],
                codice_catastale = record[2],
                provincia = record[3],
                cap = record[4],
                prefisso = record[5],
                mail = record[6],
                pec = record[7],
                telefono = record[8],
                fax = record[9],
                coordinate = Coordinata(
                    id = record[11],
                    latitudine = record[12],
                    longitudine = record[13]
                )
            )
            comuni.append(comune)
        return [comune.serializzazione() for comune in comuni], 200

    def get_comune_per_codice_catastale(self, codice_catastale):
        sql = 'SELECT * FROM comuni JOIN coordinate ON comuni.id_coordinata = coordinate.id WHERE codice_catastale = %s'
        valori = codice_catastale,
        ottenuto_db = self.repository.recupero_singolo(sql, valori)
        if isinstance(ottenuto_db, str):
            return {'codice': 500,'messaggio':ottenuto_db}, 500
        comune = Comune(
            id = ottenuto_db[0],
            nome=ottenuto_db[1],
            codice_catastale=ottenuto_db[2],
            provincia=ottenuto_db[3],
            cap=ottenuto_db[4],
            prefisso=ottenuto_db[5],
            mail=ottenuto_db[6],
            pec=ottenuto_db[7],
            telefono=ottenuto_db[8],
            fax=ottenuto_db[9],
            coordinate=Coordinata(
                id=ottenuto_db[11],
                latitudine=ottenuto_db[12],
                longitudine=ottenuto_db[13]
            )
        )
        return comune.serializzazione()

    def registrazione_comune(self, corpo_richiesta):
        sql = ('INSERT INTO comuni (nome, codice_catastale, provincia, cap, prefisso, mail, pec, telefono, fax, id_coordinata) '
               'VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)')
        sql_coordinate = 'INSERT INTO coordinate (lat, lng) VALUES (%s, %s)'

        comune = Comune.deserializzazione(corpo_richiesta)
        if isinstance(self.repository.recupero_singolo('SELECT * FROM comuni WHERE codice_catastale = %s', (comune.codice_catastale,)), tuple):
            return {'codice':400,'messaggio': 'Comune già registrato'}, 400

        valori_coordinate = comune.coordinate.latitudine, comune.coordinate.longitudine
        valori = [comune.nome, comune.codice_catastale, comune.provincia, comune.cap, comune.prefisso, comune.mail,
                  comune.pec, comune.telefono, comune.fax]

        ottenuto_db = self.repository.manipolazione_doppia_registrazione(sql_coordinate, valori_coordinate, sql, valori)

        if isinstance(ottenuto_db, str):
            return {'codice':500,'messaggio':ottenuto_db}, 500
        return {'codice':201,'messaggio':'Comune Registrato'}, 201



    def modifica_comune_per_codice_catastale(self, codice_catastale, corpo_richiesta):
        ottenuto_db_id = self.repository.recupero_singolo("SELECT id_coordinata FROM comuni WHERE codice_catastale = %s", (codice_catastale,))
        print(ottenuto_db_id)

        if not isinstance(self.repository.recupero_singolo('SELECT * FROM comuni WHERE codice_catastale = %s', (codice_catastale,)), tuple):
            return {'codice':400,'messaggio': 'Impossibile modificare un comune non esistente'}, 400

        comune = Comune.deserializzazione(corpo_richiesta)

        sql = 'UPDATE comuni SET nome = %s, provincia = %s, cap = %s, prefisso = %s, mail = %s, pec = %s, telefono = %s, fax = %s, codice_catastale = %s WHERE codice_catastale = %s'
        valori = (comune.nome, comune.provincia, comune.cap, comune.prefisso, comune.mail, comune.pec, comune.telefono, comune.fax, comune.codice_catastale, codice_catastale)

        sql_coord = "UPDATE coordinate SET lat = %s, lng = %s WHERE id = %s"
        valori_coord = (comune.coordinate.latitudine, comune.coordinate.longitudine, ottenuto_db_id[0])

        ottenuto_db = self.repository.manipolazione_doppia_generica(sql, valori, sql_coord, valori_coord)
        if isinstance(ottenuto_db, str):
            return {'codice':500,'messaggio':ottenuto_db}, 500
        return {'codice':202,'messaggio':'Comune Modificato'}, 202



    def elimina_comune_per_codice_catastale(self, codice_catastale):
        sql = 'SELECT * FROM comuni WHERE codice_catastale = %s'
        ottenuto_db = self.repository.recupero_singolo(sql, (codice_catastale,))
        if not isinstance(ottenuto_db, tuple):
            return {'codice':400,'messaggio': 'Impossibile eliminare un comune non esistente'}, 400

        id_coordinata = ottenuto_db[10]

        sql_elimina_comune = 'DELETE FROM comuni WHERE codice_catastale = %s'
        valori = (codice_catastale,)

        sql_elimina_coordinata = 'DELETE FROM coordinate WHERE id = %s'
        valori_coordinata = (id_coordinata,)

        ottenuto_db_eliminazione = self.repository.manipolazione_doppia_generica(sql_elimina_comune, valori, sql_elimina_coordinata, valori_coordinata)
        if isinstance(ottenuto_db_eliminazione, str):
            return {'codice':500,'messaggio':ottenuto_db_eliminazione}, 500

        return {'codice':203,'messaggio':'Comune e relativa Coordinata Eliminati'}, 203
