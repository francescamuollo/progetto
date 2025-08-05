import tkinter as tk

from interfacce_grafiche_utente.finestra_due import FinestraDue


class Finestra(tk.Tk): # facciamo estendere una superclasse che è in grado di fornirci delle proprietà; gli oggetti che saltano fuori sono degli oggetti di tipo finestra e di tipo tk (secondo principio di ereditarietà)

    # schema composizione menu
    schema_menu = {
        "File": ["Apri", "Nuovo", "Salva", "Nuova Finestra"],
        "Edit": ["Seleziona", "Seleziona Tutto"]
    }
    def __init__(self): # metto mouse su init e click su add superclass call per invocare super class
        super().__init__()
        self.title("Finestra Programma")
        # dimensionamento e posizionamento fisso
        self.geometry("600x600+300+50") # geometry deve essere implementata con una stringa; la voglio staccare di 300 pixel dal bordo sinistro +300 (+ coordinata x); +50 - distaccare 50 pixel dal bordo superiore (+ coordinata y)
        # dimensionamento fisso e posizionamento dinamico al centro dello schermo
        self.geometry(f"600x600+{(self.winfo_screenwidth() - 600) // 2}+{(self.winfo_screenheight() - 600) // 2}") # questo self geometry sovrascrive quello precedente
        # estensione a tutto schermo al momento del run
        self.state("zoomed")
        # generazione frame contenitore unico
        # self.generazione_contenitore()
        # generazione frame di sezione con rif
        self.laterale, self.superiore, self.inferiore, self.centrale = self.generazione_sezioni()
        # generazione componenti frame laterale con rif
        self.label, self.entry, self.button, self.label_due = self.generazione_componenti_laterali()
        # configurazione barra menu
        self.config(menu=self.generazione_menu())

    # solitamente se si vogliono aggiungere nuovi elementi non si fa direttamente sulla finestra ma si crea un frame contenitore (si chiamano frame) che occupi tutto lo spazio della finestra
    def generazione_contenitore(self):
        frame = tk.Frame(master=self, background="lightyellow") # costruiamo un oggetto di tipo frame dalla classe tk; il parametro master permette di legare il contenitore alla finestra
        # algoritmo pack: di ordinamento, che dispone i componenti affinchè questi vadano ad occupare il loro preciso spazio o si espandono orizzontalmente/verticalmente andando a occupare tutto lo spazio utile
        frame.pack(fill=tk.BOTH, expand=True) # fill ci permette di definire il senso in cui l'elemento va ad espandersi (orizzontale:x o verticale:y o both in entrambi i sensi); expand=True = usa tutto lo spazio per espanderti

    # metodo per generazione di 4 frame contenitori (sezioni di interfaccia)
    def generazione_sezioni(self):
        laterale = tk.Frame(master=self, background="lightblue", width=300) #width: larghezza
        superiore = tk.Frame(master=self, background="lightyellow", height=150)
        inferiore = tk.Frame(master=self, background="lightgreen", height=150)
        centrale = tk.Frame(master=self, background="lightgray") # questo frame deve andare a occupare tutto quello che rimane, quindi non metto nessuna grandezza
        laterale.pack(side=tk.LEFT, fill=tk.BOTH, expand=False) #dobbiamo dire se vogliamo laterale destra o sinistra (con side); vogliamo che la laterale rimanga fissa a 300, quindi expand false e non true (altrimenti si espanderebbe come la parte centrale)
        superiore.pack(side=tk.TOP, fill=tk.BOTH, expand=False)
        inferiore.pack(side=tk.BOTTOM, fill=tk.BOTH, expand=False)
        centrale.pack(fill=tk.BOTH, expand=True) # no side perchè non dobbiamo accostarlo a nessun bordo in particolare
        return laterale, superiore, inferiore, centrale # se poi andiamo a fare un metodo in cui inserire elementi dobbiamo esternalizzare gli elementi dal metodo e nel def __init__ richiamo i metodi self.laterale, self.superiore ecc = def del metodo

    # metodo per la generazione di componenti da inserire nel frame laterale (label - caselle editabili o entry - pulsanti)
    def generazione_componenti_laterali(self):
        # label
        label = tk.Label(master=self.laterale, text="Testo iniziale di default", background="lightblue",
                         foreground="red", font="Arial 12 bold") #self e basta lo legherebbe alla finestra invece noi lo vogliamo sul laterale (che è stato esternalizzato apposta per essere richiamato così)
        label.bind("<Button-3>", self.ripristino_testo) # andare a intercettare un evento che si verifica al click del tasto dx del mouse (button-3)
        # label.pack()
        label.place(x=50, y=30, width=200, height=25) # la x è da sinistra e la y è dal bordo superiore
        # casella editabile
        entry = tk.Entry(master=self.laterale, background="white", font="Arial 12")
        entry.bind("<Key>", self.recupero_testo)
        # entry.pack()
        entry.place(x=50, y=65, width=200, height=25)
        # pulsante cliccabile
        button = tk.Button(master=self.laterale, text="Clicca Qui", background="black", foreground="white",
                           font="Arial 12 bold", cursor="hand2", command=self.modifica_testo) # cursor per far cambiare l'icona del mouse quando la posizioniamo sul cursore # devo levare parentesi tonde da modifica testo perchè sennò invoca subito il metodo e non quando si clicca sul botton
        # button.pack()
        button.place(x=100, y=100, width=100, height=25)
        # ulteriore label di output
        label_due = tk.Label(master=self.laterale, background="lightblue", font="Arial 12 bold")
        label_due.place(x=50, y=140, width=200, height=25)
        # esternalizzazione oggetti
        return label, entry, button, label_due # torniamo una tupla che contiene questi tre elementi
    # problema: così facendo il pack laterale si è ridimensionato in base agli elementi che sono stati inseriti - sostituisco label.pack() con label.place() che piazza gli elementi che mi consente di dare un posizionamento e una grandezza assoluti; idem sostuituisco entry.pack con entry.place e anche button

    # separare metodi di interfaccia grafica con metodi logici
    # metodo di logica attivato al click sul pulsante
    def modifica_testo(self):
        self.label["text"] = self.entry.get() # accediamo a text, oggetto di label; get va a recuperare il testo scritto dall'utente e lo ritorna - dopo di che sovrascrive testo label
        # il testo nella entry diventa testo label e entry deve essere resettato a zero:
        self.entry.delete(0, tk.END) # cancella da 0 a fine di ciò che è stato scritto; dopo di che bisogna aggiungere command = self.modifica testo senza () nella variabile button =

    # metodo di logica attivato al click mouse dx sulla label
    def ripristino_testo(self, event):
        self.label["text"] = "Testo iniziale di default" # ripristino label a stato originale
        self.label_due["text"] = "" # ripristino label_due a stato originale
        print(event)
        # vado su componenti laterali a invocare label.bind button 3

    # metodo di logica attivato alla digitazione nella casella di input
    def recupero_testo(self, event):
        if event.keysym != "BackSpace": # se tasto premuto è diverso dal tasto che cancella (altrimenti quando premo cancella mi mette il simbolo di due parentesi []
            self.label_due["text"] += event.char # concatenare a testo di label due il nuovo carattere digitato
        else:
            self.label_due["text"] = self.label_due["text"][:-1] # mantiene il testo salvo l'ultimo carattere
        # tra costruzione entry e place bisogna fare entry.bind "key"

    # metodo per generazione e popolamento barra menu
    def generazione_menu(self):
        # creazione barra menu
        barra_menu = tk.Menu(master=self)
        # generazione item principali
        for nome_item, lista_nomi_sottoitem in Finestra.schema_menu.items():
            item_menu = tk.Menu(master=barra_menu, tearoff=0) # tearoff esclude comportamento per cui potremmo portarci in giro gli item del menu per aprirli dove si vuole
            barra_menu.add_cascade(label=nome_item, menu=item_menu)
            # generazione sottoitem
            for nome_sottoitem in lista_nomi_sottoitem:
                item_menu.add_command(label=nome_sottoitem, command= lambda c=nome_sottoitem: self.gestione_menu(c)) # se faccio self.gestione menu () non va bene perchè con le parentesi lo invoco subito, ma al contempo devo passare comando -> utili le espressioni lambda che permettono di passare un parametro; perchè non lo sto associando direttamente, ma gli sto associando una funzione lambda
        return barra_menu

    # metodo di logica per gestione generale dei comandi menu
    def gestione_menu(self, comando):
        # print(comando)
        # vado su generazione menu e aggiungo command e comando associato
        if comando == "Nuova Finestra": # gestione apertura finestra secondaria
            FinestraDue(self)

# istruzione di avvio
Finestra().mainloop() # oggetto di tipo finestra che è anche tk

