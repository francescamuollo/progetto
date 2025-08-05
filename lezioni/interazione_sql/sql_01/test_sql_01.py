from persona_repository import * # importa tutte le funzioni
from persona import Persona

# funzione per testare la registrazione
def test_registrazione():
    nome = input("Digita nome >>> ")
    cognome = input("Digita cognome >>> ")
    eta = int(input("Digita età >>> "))
    persona = Persona(nome=nome, cognome=cognome, eta=eta) # così siamo sicuri che i dati vanno a finire nel posto giusto
    print(registrazione_persona_repo(persona)) # passiamo persona che è l'oggetto che abbiamo appena assemblato

# funzione per testare ottenimento dati singoli
def test_dati_persona():
    id_persona = int(input("Digita id della persona da cercare >>> "))
    esito = dati_persona_repo(id_persona) # Persona / str / None
    if esito:
        print(esito)
    else:
        print("Errore di comunicazione con il database") # se scrivo ad esempio il nome della colonna sbagliato

# funzione per testare ottenimento dati multipli
def test_elenco_persone():
    esito = elenco_persone_repo()
    if esito is None:
        print("Errore di comunicazione con il database")
    else:
        if len(esito) == 0:
            print("Nessuna Persona Registrata")
        else:
            for persona in esito:
                print(persona)

# funzione per testare aggiornamento dati
def test_aggiornamento():
    test_elenco_persone()
    id_persona_da_modificare = int(input("Digita id della persona da modificare >>> "))
    persona = dati_persona_repo(id_persona_da_modificare) # Persona oppure str oppure None
    if persona and isinstance(persona, Persona): # se persona c'è e non è None ed è istanza della classe persona, procediamo a modificare i dati
        persona.nome = input("Modifica il Nome della persona >>> ")
        persona.cognome = input("Modifica il Cognome della persona >>> ")
        persona.eta = int(input("Modifica età della persona >>> "))
        print(aggiornamento_persona_repo(persona))

# funzione per testare eliminazione
def test_eliminazione():
    id_persona_da_eliminare = int(input("Digita id della persona da eliminare >>> "))
    print(eliminazione_persona_repo(id_persona_da_eliminare)) # se metto un id che non esiste mi restituisce 0, altrimenti 1 (che è la riga che è stata eliminata)

# funzione per testare ricerca per caratteri cognome
def test_ricerca():
    sequenza_caratteri = input("Digita caratteri per la ricerca >>> ")
    esito = elenco_persone_like_cognome_repo(sequenza_caratteri)
    if esito is not None:
        for persona in esito:
            print(persona)

# invocazione funzioni
test_registrazione()
# test_dati_persona()
# test_elenco_persone() # esce una tupla di tuple - parentesi esterne sono la tabella e parentesi interne rappresentano una tupla per ogni record
# test_aggiornamento()
# test_eliminazione()
test_ricerca()