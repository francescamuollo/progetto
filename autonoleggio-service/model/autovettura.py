from cerberus import Validator

from model.alimentazione import Alimentazione
from model.categoria import Categoria
from model.marca import Marca


class Autovettura:

    # attributo di classe per schema di validazione dati in entrata (registrazione)
    schema_registrazione = {
        "modello": {
            "required": True, # valore obbligatorio
            "type": "string",
            "regex": "^[A-Z0-9\\s!-]{1,50}$" # trattino ultimo carattere sennò lo interpreta come range
        },
        "trasmissione": {
            "required": True,  # valore obbligatorio
            "type": "string",
            "regex": "^[MA]{1}$"  # MA significa che ammettiamo solo M ed A
        },
        "numero_porte": {
            "required": True,  # valore obbligatorio
            "type": "integer",
            "regex": "^[A-Z0-9\\s!-]{1,50}$"
        },
        "immagine": {
            "required": True,  # valore obbligatorio
            "type": "string",
            "nullable": True # l'immagine può anche non essere presente, ma è richiesto il valore NULL
        },
        "tariffa_giornaliera": {
            "required": True,  # valore obbligatorio
            "type": "float"
        },
        "marca": {
            "required": True,
            "type": "dict", # a marca corrisponde un json annidato
            "schema": {
              "id": {
                  "required": True,
                  "type": "integer",
                  "min": 1 # valore minimo dell'id, legato alla proprietà integer
              }
            } # struttura del dizionario
        },
        "categoria": {
            "required": True,
            "type": "dict",  # a marca corrisponde un json annidato
            "schema": {
                "id": {
                    "required": True,
                    "type": "integer",
                    "min": 1  # valore minimo dell'id, legato alla proprietà integer
                }
            }  # struttura del dizionario
        },
        "alimentazione": {
            "required": True,
            "type": "dict",  # a marca corrisponde un json annidato
            "schema": {
                "id": {
                    "required": True,
                    "type": "integer",
                    "min": 1  # valore minimo dell'id, legato alla proprietà integer
                }
            }  # struttura del dizionario
        }
    }

    def __init__(self, id=None, modello=None, trasmissione=None, numero_porte=None, immagine=None, tariffa_giornaliera=None, marca=None, categoria=None, alimentazione=None):
        self.id = id
        self.modello = modello
        self.trasmissione = trasmissione
        self.numero_porte = numero_porte
        self.immagine = immagine
        self.tariffa_giornaliera = tariffa_giornaliera
        self.marca = marca
        self.categoria = categoria
        self.alimentazione = alimentazione

# metodo di deserializzazione (da json -> ad oggetto Cliente)
    @classmethod
    def deserializzazione(cls, json):
        return cls(
            modello=json.get("modello"),
            trasmissione=json.get("trasmissione"),
            numero_porte=json.get("numero_porte"),
            immagine=json.get("immagine"),
            tariffa_giornaliera=json.get("tariffa_giornaliera"),
            marca=Marca.deserializzazione(json.get("marca")), # parte json che permette di costruire oggetto Marca valorizzandone l'id
            categoria=Categoria.deserializzazione(json.get("categoria")),
            alimentazione=Alimentazione.deserializzazione(json.get("alimentazione"))
        )

    # metodo di serializzazione (Cliente -> json)
    def serializzazione(self):
        # return self.__dict__ # ritorna dizionario intrinseco dell'oggetto cliente (dizionario compatibile col json) - dict va bene se l'oggetto è fine a sè stesso, cosa che non è in questo caso - dict non riesce a propagarsi agli altri oggetti
        return {
            "id": self.id,
            "modello": self.modello,
            "trasmissione": self.trasmissione,
            "numero_porte": self.numero_porte,
            "immagine": self.immagine,
            "tariffa_giornaliera": self.tariffa_giornaliera,
            "marca": self.marca.serializzazione_per_autovettura(),
            "categoria": self.categoria.serializzazione_per_autovettura(),
            "alimentazione": self.alimentazione.serializzazione_per_autovettura()
        }

    # metodo di serializzazione per inclusione Autovettura in json Marca
    def serializzazione_per_marca(self):
        # return self.__dict__ # ritorna dizionario intrinseco dell'oggetto cliente (dizionario compatibile col json) - dict va bene se l'oggetto è fine a sè stesso, cosa che non è in questo caso - dict non riesce a propagarsi agli altri oggetti
        return {
            "id": self.id,
            "modello": self.modello,
            "trasmissione": self.trasmissione,
            "numero_porte": self.numero_porte,
            "immagine": self.immagine,
            "tariffa_giornaliera": self.tariffa_giornaliera,
            "categoria": self.categoria.serializzazione_per_autovettura(),
            "alimentazione": self.alimentazione.serializzazione_per_autovettura()
        }
    # levo marca così che non crei problemi utilizzare questa serializzazione dedicata all'inclusione dell'autovettura nel json della marca

    # metodo per validazione dati in entrata (registrazione)
    @classmethod
    def validazione_registrazione(cls, json): # passiamo il json con i dati da verificare
        validatore = Validator(cls.schema_registrazione)
        if validatore.validate(json): # se tutto va bene
            return True, #ritorniamo una tupla con true come primo elemento
        else:
            return False, validatore.errors # sempre tupla