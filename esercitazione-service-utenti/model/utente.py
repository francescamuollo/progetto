from cerberus import Validator

class Utente:


    schema_registrazione = {
        "nome": {
            "required": True,
            "type": "string",
            "regex": "^[a-zA-Zàèìòù\\s']{1,50}$"
            # ^tutte le lettere ammesse$; \\s sarebbe lo spazio (es. Maria Paola); ' apostrofo; tra {} prima del dollaro vi è il numero di caratteri ammessi (meglio attenersi al varchar del db); se conosco il numero preciso (es CAP) inserisco solo {5}
        },
        "cognome": {
            "required": True,
            "type": "string",
            "regex": "^[a-zA-Zàèìòù\\s']{1,50}$"
        },
        "codice_fiscale": {
            "required": True,
            "type": "string",
            "regex": "^^[A-Z]{6}[0-9]{2}[A-EHLMPR-T][0-9]{2}[A-Z][0-9]{3}[A-Z]$"
        },
        "mail": {
            "required": True,
            "type": "string",
            "regex": "^[a-zA-Z0-9._-]+@[a-zA-Z0-9._-]+\\.[a-zA-Z]{2,6}$"  # + significa almeno un carattere
        }
    }

    def __init__(self, id=None, nome=None, cognome=None, codice_fiscale=None, mail=None):
        self.id = id
        self.nome = nome
        self.cognome = cognome
        self.codice_fiscale = codice_fiscale
        self.mail = mail

    # metodo di deserializzazione (da json -> ad oggetto Utente)
    @classmethod
    def deserializzazione(cls, json):
        return cls(**json) # ** tutti, riporta tutti gli elementi del json separati tra loro

    # metodo di serializzazione (Cliente -> json); questo non è un clas method perchè ho già degli oggetti (creati con la deserializzazione)
    def serializzazione(self):
        return self.__dict__  # ritorna dizionario intrinseco dell'oggetto cliente (dizionario compatibile col json)

    @classmethod
    def validazione_registrazione(cls,json):
        validatore = Validator(cls.schema_registrazione)
        if validatore.validate(json):
            return True, # virgola perchè sennò non è una tupla
        else:
            return False, validatore.errors