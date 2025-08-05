from cerberus import Validator

class Cliente:

    # attributo di classe per schema di validazione dati di registrazione
    schema_registrazione = {
        "nome": {
            "required": True,
            "type": "string",
            "regex": "^[a-zA-Zàèìòù\\s']{1,50}$" # ^tutte le lettere ammesse$; \\s sarebbe lo spazio (es. Maria Paola); ' apostrofo; tra {} prima del dollaro vi è il numero di caratteri ammessi (meglio attenersi al varchar del db); se conosco il numero preciso (es CAP) inserisco solo {5}
        },
        "cognome": {
            "required": True,
            "type": "string",
            "regex": "^[a-zA-Zàèìòù\\s']{1,50}$"
        },
        "mail": {
            "required": True,
            "type": "string",
            "regex": "^[a-zA-Z0-9._-]+@[a-zA-Z0-9._-]+\\.[a-zA-Z]{2,6}$" # + significa almeno un carattere
        },
        "password":  {
            "required": True,
            "type": "string",
            "regex": "^(?=.*\\d)(?=.*[a-z])(?=.*[A-Z])(?=.*[@$!%*?&])[A-Za-z\\d@$!%*?&]{6,10}$"
        },
        "numero_patente":  {
            "required": True,
            "type": "string",
            "regex": "^[A-Z\\d]{1,20}$" # \\d è come se avessi scritto 0-9 (qualsiasi carattere numerico tra 0 e 9)
        }
    } # chiavi uguali al json in entrata; valore è un ulteriore dizionario per definire valida la proprietà nome

    # attributo di classe per schema di validazione dati di aggiornamento
    schema_aggiornamento = {
        "password": {
            "required": True,
            "type": "string",
            "regex": "^(?=.*\\d)(?=.*[a-z])(?=.*[A-Z])(?=.*[@$!%*?&])[A-Za-z\\d@$!%*?&]{6,10}$"
        },
        "numero_patente": {
            "required": True,
            "type": "string",
            "regex": "^[A-Z\\d]{1,20}$"  # \\d è come se avessi scritto 0-9 (qualsiasi carattere numerico tra 0 e 9)
        },
        "immagine_patente": {
            "required": True,
            "type": "string",
            "nullable": True # possibilità che il valore sia null
        }
    }

    # metodo di inizializzazione -> diamo la struttura agli oggetti cliente compatibile con la struttura di Clienti nel database
    def __init__(self, id=None, nome=None, cognome=None, mail=None, password=None, numero_patente=None, immagine_patente=None, auth_token=None): # valori default dal momento che alcune colonne ammettono valori None
        self.id = id
        self.nome = nome
        self.cognome = cognome
        self.mail = mail
        self.password = password
        self.numero_patente = numero_patente
        self.immagine_patente = immagine_patente
        self.auth_token = auth_token

    # metodo di deserializzazione (da json -> ad oggetto Cliente) -> sappiamo che entreranno degli oggetti json nella nostra app
    @classmethod
    def deserializzazione(cls, json):
        return cls(**json) # ** json permette di prendere tutti gli attributi json per ritornare l'oggetto

    # metodo di serializzazione (oggetto Cliente Python -> json)
    def serializzazione(self):
        return self.__dict__ # ritorna dizionario intrinseco dell'oggetto cliente (dizionario compatibile col json; un dizionario python è un json a tutti gli effetti)

    # metodo per validazione dati di registrazione
    @classmethod
    def validazione_registrazione(cls,json):
        validatore = Validator(cls.schema_registrazione)
        if validatore.validate(json):
            return True, # virgola perchè sennò non è una tupla
        else:
            return False, validatore.errors #errors è la proprietà che consente di accedere al registro errori riscontrati durante le operazioni di controllo

    # metodo per validazione dati di aggiornamento
    @classmethod
    def validazione_aggiornamento(cls, json):
        validatore = Validator(cls.schema_aggiornamento)
        if validatore.validate(json):
            return True,  # virgola perchè sennò non è una tupla
        else:
            return False, validatore.errors
