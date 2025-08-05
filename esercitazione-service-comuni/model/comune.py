from model.coordinata import Coordinata

class Comune:

    def __init__(self, id = None, nome = None, codice_catastale = None, provincia = None, cap = None, prefisso = None,
                 mail = None, pec = None, telefono = None, fax = None, coordinate = None):
        self.id = id
        self.nome = nome
        self.codice_catastale = codice_catastale
        self.provincia = provincia
        self.cap = cap
        self.prefisso = prefisso
        self.mail = mail
        self.pec = pec
        self.telefono = telefono
        self.fax = fax
        self.coordinate = coordinate

    @classmethod
    def deserializzazione(cls, json):
        return cls(
            id = json.get('id'), # id può essere non messo, tanto non lo inseriamo nel json
            nome = json.get('nome'),
            codice_catastale = json.get('codice_catastale'),
            provincia = json.get('provincia'),
            cap = json.get('cap'),
            prefisso = json.get('prefisso'),
            mail = json.get('mail'),
            pec = json.get('pec'),
            telefono = json.get('telefono'),
            fax = json.get('fax'),
            coordinate = Coordinata.deserializzazione(json.get('coordinate'))
        )
# coordinate = Coordinata(lat=json.get("coordinate").get("lat"), lng=json.get("coordinate").get("lng")) # al posto della deserializzazione

    def serializzazione(self):
        return {
            'id': self.id,
            'nome': self.nome,
            'codice_catastale': self.codice_catastale,
            'provincia': self.provincia,
            'cap': self.cap,
            'prefisso': self.prefisso,
            'mail': self.mail,
            'pec': self.pec,
            'telefono': self.telefono,
            'fax': self.fax,
            'coordinate': self.coordinate.serializzazione()
        }
# "coordinate": self.coordinata.__dict__ (al posto della serializzazione)