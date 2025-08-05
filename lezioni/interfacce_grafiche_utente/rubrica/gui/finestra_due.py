import tkinter as tk

from interfacce_grafiche_utente.rubrica.model.contatto import Contatto
from interfacce_grafiche_utente.rubrica.repository.contatto_repository import aggiunta_contatto_repo


# definizione classe di modellazione Finestra Secondaria (form - insieme di campi per fare inserimenti/ selezioni, per inserire/modificare nuovi dati)
class FinestraDue(tk.Toplevel): # estendiamo tk.toplevel per renderla una finestra secondaria

    # metodo di inizializzazione
    def __init__(self, principale): # mi metto sul pop up e seleziono add superclass call e passo riferimento della finestra principale
        super().__init__(master=principale) # crea collegamento e fa dipendere finestra 2 dalla finestra principale
        self.principale = principale # riferimento alla finestra primaria in tutta la classe
        self.title("Nuovo Contatto")
        # dimensionamento e posizionamento della finestra
        posizione_x = principale.winfo_rootx() + ((principale.winfo_width() - 300) // 2)
        posizione_y = principale.winfo_rooty() + ((principale.winfo_height() - 300) // 2)
        self.geometry(f"300x300+{posizione_x}+{posizione_y}")
        # riferimenti ai componenti
        self.frame = self.generazione_frame()
        self.generazione_label("Nome Contatto:", 20)
        self.entry_nome = self.generazione_entry(42) # attaccata a label (40)
        self.generazione_label("Cognome Contatto:", 77) # è statica quindi la invoco e basta
        self.entry_cognome = self.generazione_entry(99)
        self.generazione_label("Telefono Contatto:", 134) #(99+25 dell'entry precedente e lascio 10 di area)
        self.entry_telefono = self.generazione_entry(156)
        self.generazione_button("Abbandona", 45, 210, False)
        self.generazione_button("Registra", 155, 210, True)
        self.label_errore = self.generazione_label("", 250)

    # metodo per generazione frame contenitore
    def generazione_frame(self):
        frame = tk.Frame(master=self)
        frame.pack(fill=tk.BOTH, expand=True)
        return frame

    # metodo per generazione label
    def generazione_label(self, testo, posizione_y):
        label = tk.Label(master=self.frame, text=testo, anchor="w")
        label.place(x=50, y=posizione_y, width=200, height=20)
        return label

    # metodo per generazione entry (caselle editabili)
    def generazione_entry(self, posizione_y):
        entry = tk.Entry(master=self.frame)
        entry.place(x=50, y=posizione_y, width=200, height=25)
        return entry

    # metodo per generazione button
    def generazione_button(self, testo, posizione_x, posizione_y, azione):
        button = tk.Button(master=self.frame, text=testo, command=lambda a=azione: self.gestione_pulsanti(a)) # con command invoco lambda perchè se usassi le parentesi tonde invocherei subito il metodo e non è quello che voglio; quando si usano le lambda uso variabile a che si riferisce ad azione, che viene trasmessa al pulsante
        button.place(x=posizione_x, y=posizione_y, width=100, height=25)
        return button

    # metodo di logica per gestione pulsanti
    def gestione_pulsanti(self, azione): # True=registrazione, False=abbandono
        if not azione: # gestione abbandono
            self.destroy()
        else: # gestione registrazione
            if self.entry_nome.get() and self.entry_cognome.get() and self.entry_telefono.get(): # se ci tornano almeno un carattere in tutte e tre le stringhe
                contatto = Contatto(self.entry_nome.get(), self.entry_cognome.get(), self.entry_telefono.get())
                risultato = aggiunta_contatto_repo(contatto)
                if risultato:
                    self.principale.popolamento_tabella()
                    self.destroy()
                else:
                    self.label_errore["text"] = "Errore di Registrazione"
