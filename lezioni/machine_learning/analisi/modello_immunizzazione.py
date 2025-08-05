from modello_base import ModelloBase
import pandas as pd
import pycountry
from scipy.stats import pearsonr
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

class ModelloImmunizzazione(ModelloBase):

    def __init__(self, dataset_path):
        self.dataframe = pd.read_csv(dataset_path, skiprows=4)
        # quando read csv legge il file si trova 4 righe che non vanno bene quindi da errore - bisogna sistemare le prime 4 righe, oltre a passare il dataset path passo anche skiprows=4 per eliminare le prime 4 righe
        self.dataframe_sistemato = self.sistemazione_dataframe()

    # metodo di sistemazione dataframe
    def sistemazione_dataframe(self):
        # 1. drop di colonne con valori duplicati o prive di valori
        df_sistemato = self.dataframe.copy().drop(["Country Code", "Indicator Code", "Unnamed: 68"], axis=1)
        # 2. filtro per indicatori di interesse
        indicatori_interesse = [
            "Mortality rate, under-5 (per 1,000 live births)",
            "Immunization, measles (% of children ages 12-23 months)",
            "Immunization, DPT (% of children ages 12-23 months)",
            "Immunization, HepB3 (% of one-year-old children)"
        ]
        df_sistemato = df_sistemato[df_sistemato["Indicator Name"].isin(indicatori_interesse)]
        # 3. rimozione osservazioni completamente prive di valore in tutte le colonne anni
        anni = [str(anno) for anno in range(1960, 2024)] # convertiamo in str
        df_sistemato = df_sistemato.dropna(subset=anni, how="all") #dropna lavora in all ma solo andando a vedere nelle colonne specifiche (se tutte le colonne indicate sono nan) - subset definisce un "sottoinsieme" di colonne su cui applicare la condizione di eliminazione; how="all" Specifica che una riga deve essere rimossa solo se tutti i valori nelle colonne specificate in subset sono mancanti
        # 4. sostituzione dei valori nan in colonne anni con 0 (valori mancanti)
        # mettiamo 0 al posto di NaN perchè sostituire con indici statistici è impensabile, sono troppi valori
        df_sistemato[anni] = df_sistemato[anni].fillna(0)
        # 5. sostituzione colonne anni con un'unica colonna totale anni
        df_sistemato["Total Value (1960-2023)"] = df_sistemato.iloc[:, 2:].sum(axis=1)  # iloc seleziona sul dataframe in base all'indice; selezionare tutte le righe da colonna 2 a fine naturale e va a sommare sull'asse uno, depositando le somme su una nuova colonna che viene aggiunta in coda alle colonne
        df_sistemato = df_sistemato.drop(columns=anni, axis=1)
        # 6. conversione del dataframe da formato lungo a formato largo
        df_sistemato = df_sistemato.pivot_table(
            index="Country Name",
            columns="Indicator Name",
            values="Total Value (1960-2023)",
            fill_value=0
        ).reset_index () # gli indici originali devono essere azzerati; fill values = 0 # serve a riempire possibili valori nan derivanti da ristrutturazione del dataframe
        # index = colonna di rif
        # columns = nomi della colonna
        # values = da dove prende i valori
        df_sistemato.columns.name = None # da fare per non avere indicator name come intestazione indici di riga
        # 7. aggiunta colonna immunizzazione con totale valori delle varie immunizzazioni
        df_sistemato["Immunization (%)"] = df_sistemato.iloc[:, 1:4].sum(axis=1) # saltiamo colonna 0 che è country name quindi prendo 1,2,3 e l'ultima è esclusa di default scrivendo 1:4
        # 8. esclusione di regioni di aggregazione e non singoli paesi
        lista_paesi_ufficiali = [country.name for country in pycountry.countries]
        df_sistemato = df_sistemato[df_sistemato["Country Name"].isin(lista_paesi_ufficiali)] # il motivo per cui dopo l'uguale metto df sistemato e apro quadra è perchè devo prendere l'intera colonna
        # 9. aggiunta colonna mortalità con valori espressi in percentuale
        df_sistemato["Mortality rate, under-5 (%)"] = df_sistemato["Mortality rate, under-5 (per 1,000 live births)"] / 10 # al posto della standardizzazione in questo caso per mettere in relazione le due variabili mediante regressione lineare, trasformo semplicemente la colonna mortality rate in %
        return df_sistemato

    # metodo per individuazione degli indicatori di interesse
    def individuazione_indicatori(self):
        parole_chiave = ["Mortality", "Immunization"]
        valori_unici_filtrati = [value for value in self.dataframe_sistemato["Indicator Name"].unique() if any(parola in value for parola in parole_chiave)] # scorro valori presenti nel dataframe, però metto solo i valori che rispettano una condizione (any, che scorrendo la lista di parole chiave verifica che questa sequenza di caratteri sia presente nel valore rilevato)
        for valore in valori_unici_filtrati:
            print(valore)

    # metodo per correlazione e regressione lineare semplice tra immunizzazione (regressore) e mortalità (target)
    def correlazione_regressione(self):
        # analisi correlazione
        corr, p = pearsonr(self.dataframe_sistemato["Immunization (%)"], self.dataframe_sistemato["Mortality rate, under-5 (%)"])

        print(f"La correlazione di Pearson risultante tra Immunizzazione e Mortalità Infantile è {corr}")
        print(f"Il p-value sulla correlazione tra Immunizzazione e Mortalità Infantile è {format(p, ".53f")}")
        # definizione variabile target e regressore
        y = self.dataframe_sistemato[["Mortality rate, under-5 (%)"]].values.reshape(-1, 1) # target
        x = self.dataframe_sistemato[["Immunization (%)"]].values.reshape(-1, 1) # regressore
        # creazione e addestramento semplificato del modello
        regressione = LinearRegression()
        regressione.fit(x, y)
        # ottenimento della retta di regressione
        retta_regressione = regressione.predict(x) # vai a predirre il valore delle y per ogni x
        # grafico modello
        plt.scatter(x, y, s=3, color="blue")
        plt.plot(x, retta_regressione, color="red", linewidth=1.1)
        plt.title("Regressione tra Immunizzazione e Mortalità Infantile")
        plt.xlabel("Immunizzazione")
        plt.ylabel("Mortalità")
        plt.show()
        # regressione lineare negativa: al diminuire dell'immunizzazione aumenta il tasso di mortalità
        
modello = ModelloImmunizzazione("../dataset/data_09.csv")
modello.analisi_generali(modello.dataframe_sistemato)

# analisi selettiva dei valori univoci (per colonna)
colonne_no_univoci = []
for col in modello.dataframe_sistemato.columns:
    if col != "Country Name": # si droppano tutte le colonne tranne quella indicata tra virgolette
        colonne_no_univoci.append(col)
# modello.analisi_valori_univoci(modello.dataframe_sistemato, colonne_no_univoci) # in questo modo decido di quale colonna voglio vedere i valori univoci, altrimenti dovrei scrivere tutte quelle da droppare a mano (e sono troppe)
# modello.individuazione_indicatori()

modello.correlazione_regressione()