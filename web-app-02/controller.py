from flask import Flask, request, render_template, redirect
from repository.persona_repository import *
from model.persona import Persona


# istanziazione applicazione web di tipo Flask
app = Flask(__name__) #name = nome intrinseco dello script

# funzione per ottenere home page
@app.get("/")
def get_index():
    lista_persone = elenco_persone_repo()
    return render_template("index.html", lista_persone=lista_persone)

# funzione per ottenere form page -> localhost:5000/form (GET)
@app.get("/form")
def get_form():
    id_persona = request.args.get("id") # None se parametro id non presente (registrazione), oppure "n" se abbiamo il parametro (arrivo tramite link di modifica)
    if id_persona: # predisposizione per modifica
        persona = dati_persona_repo(id_persona) # recupera persona da db
        return render_template("form.html", persona=persona) # se la richiesta è arrivata ed è di modifica, recupero dal db la persona da modificare e la rendo accessibile nel form html
    return render_template("form.html")

# funzione per gestire form -> localhost:5000/form (due funzioni possono gestire lo stesso indirizzo a patto che siano con un metodo diverso, questa infatti è post e non get)
@app.post("/form")
def gestione_form():
    dati_form = request.form
    print(dati_form, type(dati_form))
    if not dati_form.get("id"): # registrazione nuova persona
        persona = Persona(nome=dati_form.get("nome"), cognome=dati_form.get("cognome"), eta=dati_form.get("eta"))
        registrazione_persona_repo(persona)
    else: # modifica persona esistente
        persona = Persona(dati_form.get("id"), dati_form.get("nome"), dati_form.get("cognome"), dati_form.get("eta"))
        aggiornamento_persona_repo(persona)
    return redirect("/")

# funzione specifica per gestire richiesta di eliminazione -> localhost:5000/elimina
@app.get("/elimina")
def gestione_eliminazione():
    id_persona = request.args.get("id")
    eliminazione_persona_repo(id_persona)
    return redirect("/")

# blocco condizionale di eseguibilità
if __name__ == "__main__":
    app.run(debug=True) # debug=True abilita una modalità di sviluppo che semplifica notevolmente il processo di debugging e testing della tua applicazione Flask