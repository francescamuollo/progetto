from modello_base import ModelloBase
import pandas as pd
from scipy.stats import chi2_contingency, contingency, spearmanr
import matplotlib.pyplot as plt

class ModelloTitanic(ModelloBase):

    # metodo di inizializzazione
    def __init__(self, dataset_path):
        self.dataframe = pd.read_csv(dataset_path)
        # self.dataframe_sistemato = self.sistemazione_dataframe()
        self.contingenza_classe = self.tabella_contingenza("Classe Passeggero", "Sopravvissuto")
        self.contingenza_genere = self.tabella_contingenza("Genere", "Sopravvissuto")
        self.correlazione_spearman("Eta", "Sopravvissuto")
        self.grafici_contingenza()
        self.grafico_spearman()
        self.grafico_ripartizione()

    # metodo di istanza per sistemazione dataframe
    def sistemazione_dataframe(self):
        # 1. drop delle colonne inutili ai fini del modello
        variabili_da_droppare = ["name", "ticket", "fare", "cabin", "embarked", "home.dest", "boat", "body"]
        df_sistemato = self.dataframe.drop(variabili_da_droppare, axis=1) # non andiamo ad agire sul dataframe ma ne creiamo uno secondario
        # 2. drop osservazione con tutti i valori nan
        df_sistemato = df_sistemato.drop(index=1309, axis=0) # se lavoro su righe (osservazioni) axis = 0
        # 3. sostituzione valori nan colonna age con mediana
        # df_sistemato["age"] = df_sistemato["age"].fillna(df_sistemato["age"].median()) # si sostituiscono i valori mancanti con la mediana (rispetto alla media risente meno degli outliers
        # ovviare al problema dello sbalzo degli outliers sostituendo valori nan con mediana age; mediana per eta dei gruppi formati attraverso classe e sesso passeggero
        df_sistemato["age"] = (df_sistemato.groupby(["pclass", "sex"])["age"]
                               .apply(lambda x: x.fillna(x.median())).reset_index(level=[0,1], drop=True))  #questa ultima parte mantiene l-indicizzazione originale
        # 4. rimappatura valori colonna sex (0: female - 1: male) - meglio farla perche gli algoritmi machine learning lavorano con i numeri; possiamo farlo perche abbiamo visto che ci sono solo due valori univoci
        df_sistemato["sex"] = df_sistemato["sex"].map({"female":0, "male":1})
        # 5. modifica nomi colonne
        df_sistemato = df_sistemato.rename(columns={
            "pclass": "Classe Passeggero",
            "survived": "Sopravvissuto",
            "sex": "Genere",
            "age": "Eta",
            "sibsp": "Fratelli/Coniugi",
            "parch": "Genitori/Figli"
        })
        # 6. conversione di tipo float in tipo int
        for col in df_sistemato:
            df_sistemato[col] = df_sistemato[col].astype(int)
        return df_sistemato

    # metodo per ottenere tabelle di contingenza - test chi quadro e Cramer (correlazione tra variabili categoriali)
    def  tabella_contingenza(self, column, target):
        # generazione e stampa tabella di contingenza
        tabella_contingenza = pd.crosstab(self.dataframe[column], self.dataframe[target]) # passiamo come argomento le colonne che vogliamo correlare
        # sostituzione label
        tabella_contingenza.columns = tabella_contingenza.columns.map({0:"Deceduti", 1:"Sopravvissuti"})
        if column == "Classe Passeggero":
            tabella_contingenza.index = tabella_contingenza.index.map({1:"1^ classe", 2:"2^ classe", 3:"3^ classe"})
        else:
            tabella_contingenza.index = tabella_contingenza.index.map({0: "Femmine", 1: "Maschi"})
        print(f"TABELLA DI CONTINGENZA {column}-{target}:", tabella_contingenza, sep="\n")
        # test chi quadro e stampa esito #p value ci dice se dobbiamo accettare o rifiutare l`ipotesi nulla (ovvero nessuna correlazione tra le due variabili)
        chi2, p, dof, expected = chi2_contingency(tabella_contingenza)
        print(f"Il p-value risultante dal test del chi quadro sulla tabella di contingenza {column}-{target} e`: {p}")
        print(f"Notazione non scientifica del p-value -> {format(p, ".53f")}") #.53f e` il limite massimo decimali
        # dobbiamo rifiutare l`ipotesi nulla in quanto p-value e` inferiore di 0,05 per entrambe le correlazioni
        # calcolo indice di Cramer e stampa del valore
        cramer = contingency.association(tabella_contingenza, method="cramer")
        print(f"L`indice di Cramer calcolato sulla tabella di contingenza {column}-{target} e` pari a -> {cramer}")
        # l`indice di Cramer si considera da 0 a 0.1 che l`associazione e trascurabile; da 0.1 a 0.3 bassa; da 0.3 a 0.5 moderata; e da 0.5 in su alta; 1 - perfetta
        return tabella_contingenza
    # Spearman -1: correlazione negativa perfetta, se una variabile aumenta l`altra diminuisce; 0: Un valore di 0 indica nessuna correlazione monotona; e 1: indica una correlazione monotona positiva perfetta (cioè, all'aumentare di una variabile, l'altra aumenta sempre)

    # metodo per ottenere correlazione di Spearman (correlazione tra variabile quantitativa e categoriale)
    def correlazione_spearman(self, column, target):
        spearman_corr, p = spearmanr(self.dataframe[column], self.dataframe[target]) #p value va a darci una conferma di un ulteriore indice
        print(f"La correlazione di Spearman risultante tra {column} e {target} risulta pari a {spearman_corr}")
        print(f"Il p-value sulla correlazione di Spearman tra {column} e {target} risulta pari a {p}")
        # accettiamo l`ipotesi nulla, quindi eta e sopravvissuto non sono correlati
        # il print lo chiamiamo nel __init__ quando inizializzo correlazione spearman

    # metodo per generare grafici a barre partendo da tabelle di contingenza
    def grafici_contingenza(self):
        # generazione figura
        figura, cella = plt.subplots(1, 2, figsize=(12, 5))
        # 1. primo grafico - sopravvivenza per classe
        self.contingenza_classe.plot(kind="bar", ax=cella[0], color=["red", "green"])
        cella[0].set_title("Frequenza di Sopravvivenza per Classe Passeggero")
        cella[0].set_xlabel("Classe Passeggero")
        cella[0].set_ylabel("Frequenza")
        #legenda
        cella[0].legend(title="Legenda")
        cella[0].tick_params(axis="x", rotation=0)  # sull`asse x mette label in orizzontale senno di default le mette in verticale
        # 2. secondo grafico - sopravvivenza per genere
        self.contingenza_genere.plot(kind="bar", ax=cella[1], color=["red", "green"])
        cella[1].set_title("Frequenza di Sopravvivenza per Genere Passeggero")
        cella[1].set_xlabel("Genere Passeggero")
        cella[1].set_ylabel("Frequenza")
        # legenda
        cella[1].legend(title="Legenda")
        cella[1].tick_params(axis="x", rotation=0)
        # show della figura
        plt.tight_layout() # aggiustamento spazi per sfruttare sovrapposizioni
        plt.show()
        # invochiamo il metodo contingenza nel __init__

    # metodo per generare grafico a dispersione per dimostrare correlazione di Spearman
    def grafico_spearman(self):
        # generazione figura
        plt.figure(figsize=(8, 5))
        # grafico unico (asse x = eta, asse y = sopravvivenza)
        plt.scatter(self.dataframe["Eta"], self.dataframe["Sopravvissuto"], alpha=0.5, color="blue") # alpha da la trasparenza delle osservazioni
        plt.title("Distribuzione Eta vs Sopravvivenza")
        plt.xlabel("Eta del passeggero")
        plt.ylabel("Sopravvissuto (0 = No, 1 = Si)")
        # show della figura
        plt.show()
        # richiamo sempre nel __init__
        # essendo i puntini distribuiti equamente tra sopravvissuti e non, questo ci conferma una non correlazione tra sopravvivenza ed eta

    # metodo per generare grafico a torta per ripartizione sopravvissuti-deceduti
    def grafico_ripartizione(self):
        # conteggio generale osservazioni
        sopravvissuti_deceduti = self.dataframe["Sopravvissuto"].value_counts() # conteggio delle osservazioni
        sopravvissuti_deceduti.plot(kind="pie", autopct="%1.1f%%", startangle=90, colors=["red", "green"],
                                    labels=sopravvissuti_deceduti.index.map({0:"Deceduti", 1:"Sopravvissuti"})) # %1.1f%% rappresenta nei numeri percentuali un solo decimale; startangle fa partire la prima fetta di torta a 90 gradi
        plt.title("Distribuzione Sopravvissuti-Deceduti")
        plt.ylabel("")
        # show grafico
        plt.show()
        #richiamo nel __init__

# utilizzo del modello
modello = ModelloTitanic("../dataset_sistemati/data_04.csv")
# modello.analisi_generali(modello.dataframe) # dataframe_sistemato diventa solo dataframe una volta che ho salvato dataframe_sistemato come nuovo dataset
# modello.analisi_valori_univoci(modello.dataframe_sistemato, ["Eta", "Fratelli/Coniugi", "Genitori/Figli"]) # da non includere perche inutili
# modello.individuazione_outliers(modello.dataframe_sistemato, ["Genere"])
# mettiamo il df sistemato su file per salvarlo
# modello.dataframe_sistemato.to_csv("../dataset_sistemati/data_04.csv", index=False) #index=False, indica che gli indici che vengono proposti in fase di osservazione non vengono riproposti sul nuovo file (dal momento che gli indici vengono ricreati)