# Realizzare, sfruttando il paradigma Object Oriented e le specifiche del modulo
# tkinter, un applicativo dotato di interfaccia grafica che permetta di convertire un valore
# indicato dall'utente in metri nelle corrispondenti misure espresse in pollici e miglia.
# Il software dovrà anche prevedere una modalità di reset e si raccomanda di prestare
# particolare attenzione alla prevenzione di potenziali eccezioni.

import tkinter as tk

class Convertitore(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Convertitore")
        self.geometry(f"600x600+{(self.winfo_screenwidth() - 600) // 2}+{(self.winfo_screenheight() - 600) // 2}")
        self.state("zoomed")
        self.frame = self.generazione_contenitore()
        self.label, self.entry, self.button, self.label_miglia, self.label_pollici = self.generazione_elementi()

    def generazione_contenitore(self):
        frame = tk.Frame(master=self, background="lightgreen")
        frame.pack(fill=tk.BOTH, expand=True)
        return frame

    def generazione_elementi(self):
        label = tk.Label(master=self.frame, text="Inserire valore da convertire", background="white",
                         foreground="black", font="Arial 12 bold")
        label.place(x=((self.winfo_screenwidth()-450) // 2), y=((self.winfo_screenheight()-400) // 2), width=500, height=25)
        entry = tk.Entry(master=self.frame, background="white", font="Arial 12")

        entry.place(x=((self.winfo_screenwidth()-450) // 2), y=((self.winfo_screenheight()-400) // 2) + 40, width=500, height=25)
        button = tk.Button(master=self.frame, text="Converti", background="black", foreground="white",
                           font="Arial 12 bold", cursor="hand2", command=self.conversione)
        button.place(x=((self.winfo_screenwidth()-450) // 2), y=((self.winfo_screenheight()-400) // 2) + 80, width=500, height=25)
        botton_reset = tk.Button(master=self.frame, text="Reset", font="Arial 12 bold", background="lightgreen", foreground="black", command=self.reset)
        botton_reset.place(x=((self.winfo_screenwidth()-450) // 2), y=((self.winfo_screenheight()-50) // 2) + 80, width=500, height=25)
        label_pollici = tk.Label(master=self.frame, text="Pollici:", background="lightgreen", foreground="black", font="Arial 12 bold")
        label_pollici.place(x=((self.winfo_screenwidth()-700) // 2), y=((self.winfo_screenheight()-200) // 2) + 40, width=500, height=25)
        label_miglia = tk.Label(master=self.frame, text="Miglia:", background="lightgreen", foreground="black", font="Arial 12 bold")
        label_miglia.place(x=((self.winfo_screenwidth()-700) // 2), y=((self.winfo_screenheight()-100) // 2) + 40, width=500, height=25)
        return label, entry, button, label_miglia, label_pollici,

    def conversione(self):
        try:
            metri = float(self.entry.get())
            pollici = metri * 39.37
            miglia = metri / 1609.34
            self.label_pollici.config(text=f"Pollici: {pollici:.2f}")
            self.label_miglia.config(text=f"Miglia: {miglia:.2f}")
        except ValueError:
            self.label_pollici.config(text="Pollici: Errore")
            self.label_pollici.config(text="Miglia: Errore")

    def reset(self):
         self.label_pollici.config(text="Pollici:")
         self.label_miglia.config(text="Miglia:")
         self.entry.delete(0, tk.END)




# pollici = metri * 39.3701
# miglia = metri / 1609.34

# istruzione di avvio
Convertitore().mainloop()
