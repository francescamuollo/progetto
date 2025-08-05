from modello_base import ModelloBase
import pandas as pd
from scipy.stats import chi2_contingency, contingency
import matplotlib.pyplot as plt

class ModelloUniversita(ModelloBase):
    def __init__(self, dataset_path):
        self.dataframe = pd.read_csv(dataset_path)
        self.dataframe_sistemato = self.sistemazione_dataframe()
        self.tabella_contingenza("Qualifica")
        self.tabella_contingenza("Genere")

    def sistemazione_dataframe(self):
        df_sistemato = self.dataframe.copy()
        df_sistemato = df_sistemato.dropna(axis=1, how="all")
        colonne_unico_valore = []
        for col in df_sistemato.columns:
            if df_sistemato[col].nunique() < 2:
                colonne_unico_valore.append(col)
        df_sistemato = df_sistemato.drop(colonne_unico_valore, axis=1)
        df_sistemato = df_sistemato.drop(["TIME_PERIOD"], axis=1)
        indici_righe_da_eliminare = df_sistemato.index[(df_sistemato["TYPE_UNIV_MANAGEMENT"] == 9) | (df_sistemato["FACULTY_TYPE"] == 99) | (df_sistemato["TITLE"] == 9) | (df_sistemato["SEX"] == 9)]
        df_sistemato = df_sistemato.drop(indici_righe_da_eliminare, axis=0)
        df_sistemato = df_sistemato.rename(columns = {"TYPE_UNIV_MANAGEMENT":"Tipo Università", "FACULTY_TYPE":"Facoltà", "SEX":"Genere", "TITLE":"Qualifica", "OBS_VALUE":"Valore Osservato"})
        return df_sistemato

    def tabella_contingenza(self, column):
        tabella_contingenza = pd.crosstab(self.dataframe_sistemato[column], self.dataframe_sistemato["Facoltà"], values=self.dataframe_sistemato["Valore Osservato"], aggfunc="sum")
        tabella_contingenza.columns = tabella_contingenza.columns.map({
            1: "Agraria", 2: "Architettura", 3: "Chimica Industriale", 4: "Conservazione Beni Culturali",
            5: "Economia", 6: "Farmacia", 7: "Giurisprudenza", 8: "Ingegneria", 9: "Lettere e Filosofia",
            10: "Lingue e Letterature Straniere", 11: "Medicina e Chirurgia", 12: "Medicina Veterinaria",
            13: "Psicologia", 14: "Scienze Ambientali", 15: "Scienze della Formazione",
            16: "Scienze Matematiche, Fisiche e Naturali", 17: "Scienze Motorie", 18: "Scienze Politiche",
            19: "Scienze Statistiche", 20: "Sociologia", 21: "Altro"
        })
        if column == "Qualifica":
            tabella_contingenza.index = tabella_contingenza.index.map({1:"Professore Ordinario", 2:"Professore Associato", 3:"Ricercatore"})
        else:
            tabella_contingenza.index = tabella_contingenza.index.map({1: "Maschi", 2:"Femmine"})
        print(f"***** TABELLA CONTINGENZA {column}-Facoltà *****", tabella_contingenza.transpose().to_string(), sep="\n")
        chi2, p, dof, expected = chi2_contingency(tabella_contingenza)
        print(f"Il p-value risultante da test del chi-quadro tra {column}-Facoltà è {format(p, ".53f")}")
        cramer = contingency.association(tabella_contingenza, method="cramer")
        print(f"L`indice di Cramer calcolato sulla tabella di contingenza {column}-Facoltà e` pari a -> {cramer}")
        self.grafico_contingenza(tabella_contingenza, column)
        return tabella_contingenza

    @staticmethod
    def grafico_contingenza(tabella_contingenza, colonna):
        tabella_contingenza.transpose().plot(kind="bar") # levo stacked=True per mettere le 3 barre vicine invece che una sola
        plt.title(f"{colonna} - Facoltà")
        plt.xlabel(colonna)
        plt.ylabel("Valore osservato")
        plt.legend()
        plt.tick_params(rotation=90, axis="x") # labelsize=6 se si vuole diminuire / aumentare la grandezza delle scritte
        plt.tight_layout()
        plt.show()

modello = ModelloUniversita("../dataset/docenti.csv")
# modello.analisi_generali(modello.dataframe_sistemato)
# modello.analisi_valori_univoci(modello.dataframe_sistemato)