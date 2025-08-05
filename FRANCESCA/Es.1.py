import pandas as pd
from matplotlib import pyplot as plt, axis
from scipy.stats import chi2_contingency, contingency, spearmanr

class People():

    def __init__(self, dataseth_path):
        self.dataframe = pd.read_csv(dataseth_path)
        self.dataframe_sistemato, self.dataframe_quantitative, self.dataframe_categoriali = self.sistemazione_dataframe()
        self.correlazione_categoriali()
        self.confronto_correlazioni_quantitative()

    def sistemazione_dataframe(self):
        df_sistemato = self.dataframe.copy()
        for col in df_sistemato.columns:
            df_sistemato[col] = df_sistemato[col].replace("?",None)
        for col in df_sistemato.columns:
            df_sistemato[col] = df_sistemato[col].fillna(df_sistemato[col].mode()[0])
        variabili_categoriali = df_sistemato[["workclass", "education", "target"]]
        variabili_quantitative = df_sistemato[["age", "education-num", "target"]]
        return df_sistemato, variabili_quantitative, variabili_categoriali

    def correlazione_categoriali(self):
        risultati_confronto = {
            "variabile": [],
            "p-value": [],
            "cramer": []
        }
        for col in self.dataframe_categoriali:
            if col != "target":
                tabella_contingenza = pd.crosstab(self.dataframe_categoriali[col], self.dataframe_categoriali["target"])
                chi2, p, dof, expected = chi2_contingency(tabella_contingenza)
                cramer = contingency.association(tabella_contingenza, method="cramer")
                risultati_confronto["variabile"].append(col)
                risultati_confronto["p-value"].append(format(p, ".53f"))
                risultati_confronto["cramer"].append(cramer)
        df_risultati = pd.DataFrame(risultati_confronto)
        print("********** CONFRONTO CORRELAZIONI CATEGORIALI **********", df_risultati.to_string(), sep="\n")

    # metodo per individuazione della miglior correlazione tra quantitative e target
    def confronto_correlazioni_quantitative(self):
        risultati_confronto = {
            "variabile": [],
            "p-value": [],
            "spearman": []
        }
        for col in self.dataframe_quantitative:
            if col != "target":
                spearman_corr, p = spearmanr(self.dataframe_quantitative[col], self.dataframe_quantitative["target"])
                risultati_confronto["variabile"].append(col)
                risultati_confronto["p-value"].append(format(p, ".53f"))
                risultati_confronto["spearman"].append(spearman_corr)
        df_risultati = pd.DataFrame(risultati_confronto)
        print("********** CONFRONTO CORRELAZIONI QUANTITATIVE **********", df_risultati.to_string(), sep="\n")

modello = People("../Esercitazioni/esercitazione_5/dataset/06.people.csv")





