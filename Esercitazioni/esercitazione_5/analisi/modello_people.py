from modello_base import ModelloBase
import pandas as pd
from scipy.stats import chi2_contingency, contingency, spearmanr
import matplotlib.pyplot as plt

class ModelloPeople(ModelloBase):

    # metodo di inizializzazione
    def __init__(self, dataset_path):
        self.dataframe = pd.read_csv(dataset_path)
        self.dataframe_semplificato = self.dataframe_semplificato()
        self.contingenza_colore_pelle = self.tabella_contingenza("Colore della pelle", "Reddito")
        self.contingenza_genere = self.tabella_contingenza("Genere", "Reddito")
        self.contingenza_livello_istruzione = self.tabella_contingenza("Tipo di relazione", "Reddito")
        self.contingenza_stato_civile = self.tabella_contingenza("Stato civile", "Reddito")
        self.contingenza_occupazione = self.tabella_contingenza("Occupazione", "Reddito")
        self.contingenza_relazione = self.tabella_contingenza("Tipo di relazione", "Reddito")
        self.correlazione_spearman("Eta", "Reddito")
        self.correlazione_spearman("Ore lavorative settimanali", "Reddito")
        self.grafici_contingenza()
        self.grafico_spearman("Eta")
        self.grafico_spearman("Ore lavorative settimanali")


    def dataframe_semplificato(self):
        variabili_da_droppare = ["fnlwgt", "capital-gain", "capital-loss", "occupation"]
        df_sistemato = self.dataframe.drop(variabili_da_droppare, axis=1)
        df_sistemato["sex"] = df_sistemato["sex"].map({"Female": 0, "Male": 1})
        df_sistemato["race"] = df_sistemato["race"].map({"White": 0, "Black": 1, "Asian-Pac-Islander": 2, "Amer-Indian-Eskimo": 3, "Other":4})
        df_sistemato["target"] = df_sistemato["target"].map({"<=50K": 0, ">50K": 1})
        df_sistemato["education"] = df_sistemato["education"].map(
            {"Preschool": 0, "1st-4th": 1, "5th-6th": 1, "7th-8th": 2, "9th": 3, "10th": 3, "11th": 3, "12th": 3,
             "HS-grad": 3, "Some-college": 3, "Assoc-acdm": 4, "Assoc-voc": 3, "Bachelors": 4, "Masters": 5,
             "Doctorate": 5, "Prof-school": 5})
        df_sistemato["marital-status"] = df_sistemato["marital-status"].map(
            {"Never-married": 0, "Married-civ-spouse": 1, "Married-AF-spouse": 1, "Divorced": 2, "Separated": 2, "Widowed": 2, "Married-spouse-absent": 2})
        moda = df_sistemato["workclass"].mode().iloc[0] # si può anche sostituire il ? con nan e poi con la moda
        df_sistemato["workclass"] = df_sistemato["workclass"].replace("?", moda)
        df_sistemato["workclass"] = df_sistemato["workclass"].map({"State-gov": 0, "Self-emp-not-inc": 1, "Private": 2, "Federal-gov": 3, "Local-gov": 4,
                                                                   "Self-emp-inc": 5, "Without-pay": 6, "Never-worked": 7})
        df_sistemato["relationship"] = df_sistemato["relationship"].map(
            {"Not-in-family": 0, "Husband": 1, "Wife": 1, "Own-child": 2, "Unmarried": 3,
             "Other-relative": 4})
        df_sistemato = df_sistemato.rename(columns={
            "age": "Eta",
            "race": "Colore della pelle",
            "sex": "Genere",
            "hours-per-week": "Ore lavorative settimanali",
            "target": "Reddito",
            "education": "Livello di istruzione",
            "marital-status": "Stato civile",
            "workclass": "Occupazione",
            "relationship": "Tipo di relazione"
        })
        return df_sistemato

    def tabella_contingenza(self, column, target):

        tabella_contingenza = pd.crosstab(self.dataframe_semplificato[column], self.dataframe_semplificato[target]) # Quando usi le parentesi quadre [] su un DataFrame Pandas, Python interpreta ciò come un'operazione di selezione di colonna; column e target sono le stringhe che vengono passate alla funzione
        # pd.crosstab() è una funzione di Pandas che crea una tabella di contingenza.
        tabella_contingenza.columns = tabella_contingenza.columns.map({0:"<=50K", 1:">50K"}) # .columns è un attributo di un DataFrame che restituisce un oggetto Index contenente i nomi delle colonne del DataFrame
        if column == "Colore della pelle":
            tabella_contingenza.index = tabella_contingenza.index.map({0: "Bianco", 1: "Nero", 3:"Asiatico", 4:"Minoranze americane", 5:"Altro"})
        elif column == "Livello di istruzione":
            tabella_contingenza.index = tabella_contingenza.index.map({0: "Asilo", 1: "Elementari/Medie", 2:"Superiori", 3:"Triennale", 4:"Magistrale", 5:"Dottorato"})
        elif column == "Stato civile":
            tabella_contingenza.index = tabella_contingenza.index.map(
                {0: "Mai sposato", 1: "Sposato", 2: "Separato dal coniuge"})
        elif column == "Occupazione":
            tabella_contingenza.index = tabella_contingenza.index.map(
                {0: "State-gov", 1: "Self-emp-not-inc", 2: "Private", 3: "Federal-gov", 4: "Local-gov", 5: "Self-emp-inc", 6: "Without-pay", 7: "Never-worked"})
        elif column == "Tipo di relazione":
            tabella_contingenza.index = tabella_contingenza.index.map(
                {0: "Non ha famiglia", 1: "Sposato/a", 2: "Ha un figlio/a", 3: "Non è sposato/a", 4: "Altro parente"})
        else:
            tabella_contingenza.index = tabella_contingenza.index.map({0: "Femmine", 1: "Maschi"})
        print(f"TABELLA DI CONTINGENZA {column}-{target}:", tabella_contingenza, sep="\n")
        chi2, p, dof, expected = chi2_contingency(tabella_contingenza)
        print(f"Il p-value risultante dal test del chi quadro sulla tabella di contingenza {column}-{target} e`: {p}")
        print(f"Notazione non scientifica del p-value -> {format(p, ".53f")}")
        cramer = contingency.association(tabella_contingenza, method="cramer")
        print(f"L`indice di Cramer calcolato sulla tabella di contingenza {column}-{target} e` pari a -> {cramer}")
        return tabella_contingenza

    def correlazione_spearman(self, column, target):
        spearman_corr, p = spearmanr(self.dataframe_semplificato[column], self.dataframe_semplificato[target]) #p value va a darci una conferma di un ulteriore indice
        print(f"La correlazione di Spearman risultante tra {column} e {target} risulta pari a {spearman_corr}")
        print(f"Il p-value sulla correlazione di Spearman tra {column} e {target} risulta pari a {p}")
        # assenza di relazione tra le tre variabili considerate (eta, anni di studio e ore lavorative) e reddito

    def grafici_contingenza(self):

        figura, cella = plt.subplots(2, 2, figsize=(12, 5))

        self.contingenza_colore_pelle.plot(kind="bar", ax=cella[0, 0], color=["red", "green"])
        cella[0,0].set_title("Valore reddito per colore della pelle")
        cella[0,0].set_xlabel("Colore della pelle")
        cella[0,0].set_ylabel("Valore Reddito")
        cella[0,0].legend(title="Legenda")
        cella[0,0].tick_params(axis="x", rotation=0)

        self.contingenza_genere.plot(kind="bar", ax=cella[0, 1], color=["red", "green"])
        cella[0,1].set_title("Valore reddito per Genere")
        cella[0,1].set_xlabel("Genere")
        cella[0,1].set_ylabel("Valore Reddito")
        # legenda
        cella[0,1].legend(title="Legenda")
        cella[0,1].tick_params(axis="x", rotation=0)

        self.contingenza_relazione.plot(kind="bar", ax=cella[1, 0], color=["red", "green"])
        cella[1,0].set_title("Valore reddito per Tipo di relazione")
        cella[1,0].set_xlabel("Tipo di relazione")
        cella[1,0].set_ylabel("Valore Reddito")
        # legenda
        cella[1,0].legend(title="Legenda")
        cella[1,0].tick_params(axis="x", rotation=0)

        self.contingenza_stato_civile.plot(kind="bar", ax=cella[1, 1], color=["red", "green"])
        cella[1,1].set_title("Valore reddito per Stato civile")
        cella[1,1].set_xlabel("Stato civile")
        cella[1,1].set_ylabel("Valore Reddito")
        # legenda
        cella[1,1].legend(title="Legenda")
        cella[1,1].tick_params(axis="x", rotation=0)

        # show della figura
        plt.tight_layout()
        plt.show()
        # Dai grafici e possibili notare una bassa correlazione tra razza e reddito, mentre il genere influisce maggiormente (gli uomini mostrano una percentuale di guadagno piu alta)

    def grafico_spearman(self, column):
        plt.figure(figsize=(8, 5))
        plt.scatter(self.dataframe_semplificato[column], self.dataframe_semplificato["Reddito"], alpha=0.5, color="blue")
        plt.title(f"Distribuzione {column} vs Reddito")
        plt.xlabel(column)
        plt.ylabel("Reddito (0 = <=50K, 1 = >50K)")
        plt.show()


modello = ModelloPeople("../dataset/06.people.csv")
# modello.analisi_generali(modello.dataframe)
# modello.analisi_valori_univoci(modello.dataframe)
# modello.analisi_valori_univoci(modello.dataframe_semplificato)