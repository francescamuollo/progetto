from flask import Flask, request, render_template # Flask: serve ad avere l'app web; request: ci aiuta a gestire bene le richieste e ad interagire con loro per bene


# istanziazione applicazione web con Flask
app = Flask(__name__) # nome intrinseco del file su cui vado a lavorare -> elemento di controllo dell'app

# funzione #1: gestione richiesta inviata a indirizzo localhost:5000
@app.get("/") # decoratore app che fa capire che questa funzione sa gestire una determinata richiesta che arriva col metodo GET + devo indicare quale richiesta è ("/")
def funzione_uno():
    return "Ciao, benvenuto/a in questa applicazione" # contenuto risposta

# funzione #2: gestione richiesta inviata a localhost:5000/due per diversificarla dalla prima e farla più specifica
@app.get("/due") # speicifico /due per non farla entrare in conflitto con fuzione_uno
def funzione_due():
    return "<h1>Ciao</h1>" #apertura e chiusura tag in html: <h1></h1> -> grassetto

# funzione #3: gestione richiesta inviata a localhost:5000/tre? sx del ? - indirizzo a cui inviare la richiesta; dx del ? - allegato (es ?nome=Mario&cognome=Rossi)
@app.get("/tre")
def funzione_tre():
    nome_utente = request.args.get("nome", default="Utente") # args accede agli argomenti della richiesta; default= "" serve ad inserire un valore di default nel caso in cui non si inserisca nessuna coppia chiave valore di rif (in questo caso nome = e cognome =)
    cognome_utente = request.args.get("cognome", default="Ignoto") # nelle () c'è la chiave
    return f"<h1>Benvenuto/a {nome_utente} {cognome_utente}</h1>"
#cerco sul web: http://localhost:5000/tre?nome=Mario&cognome=Rossi

# funzione #4: gestione richiesta inviata a localhost:5000/quattro?numero=10
@app.get("/quattro")
def funzione_quattro():
    numero_ricevuto = request.args.get("numero", type=int, default=5) # type int forza l'app a recuperare ciò che riceve come numero intero, altrimenti da errore; di default do 5, così se viene inserita una stringa o eliminata la chiave + valore, inserisce 6 di default
    numero_ricevuto += 1 # incrementiamo di 1 il numero ricevuto
    return str(numero_ricevuto) # ritorna una stringa, poichè sennò da errore (non può tornare un int ma devo convertirlo)
# possiamo anche fare un try except eliminando type e default

# ***************** GESTIONE INTERFACCE GRAFICHE ******************** #

# funzione per gestire richiesta indirizzata a  localhost:5000/index?nome=Davide
# la risposta consiste nel ritornare il contenuto del template index.html
@app.get("/index")
def get_index():
    nome_utente = request.args.get("nome", default="Ignoto")
    return render_template("index.html", n=nome_utente) # nell'andare a chiamare il template, registro in una locazione di memoria il valore della variabile nome_utente associata a una chiave n

# funzione per gestire richiesta indirizzata a localhost:5000/about
# la risposta consiste nel ritornare il contenuto del template about.html
@app.get("/about")
def get_about():
    nome_utente = request.args.get("nome") # ho dovuto aggiungere /nome={{n}} nella sezione 'about' e questo qui, senno switchando le pagine il server si dimentica quello che c'era nella homepage. In questo modo anche spostandoci nelle pagine rimane Benvenuto/a nome e non Ignoto
    return render_template("about.html", n=nome_utente)

# blocco condizionale di eseguibilità script -> serve a identificare in un progetto in cui ci sono tanti file, quello che è lo script eseguibile (che avvia l'app)
if __name__ == "__main__":
    app.run()