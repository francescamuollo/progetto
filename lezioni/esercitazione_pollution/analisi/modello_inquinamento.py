import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import pearsonr
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error

from machine_learning.analisi.modello_base import ModelloBase


class ModelloInquinamento(ModelloBase):
    def __init__(self, dataset_path):
        self.dataframe = pd.read_csv(dataset_path)
        self.dataframe_sistemato, self.scaler = self.sistemazione_dataframe()
        self.individuazione_correlazioni()
        self.regressione_lineare_semplice("SO2")
        self.regressione_lineare_semplice("NO2")

    def sistemazione_dataframe(self):
            df_sistemato = self.dataframe.copy()
            df_sistemato = df_sistemato[df_sistemato["Air Quality"] != "Good"]
            df_sistemato = df_sistemato[df_sistemato["Air Quality"] != "Hazardous"]
            df_sistemato = df_sistemato[df_sistemato ["SO2"] > 0]
            df_sistemato = df_sistemato.drop(["Air Quality"], axis=1)

            colonne_da_scalare = df_sistemato.drop(["NO2", "SO2"], axis=1)
            scaler = StandardScaler()
            colonne_scalate = scaler.fit_transform(colonne_da_scalare)
            df_scalato = pd.DataFrame(colonne_scalate, columns=colonne_da_scalare.columns, index=df_sistemato.index) # index permette di riassegnare gli indici originali anche con valori droppati nelle righe
            df_sistemato = pd.concat([df_scalato, df_sistemato["NO2"], df_sistemato["SO2"]], axis=1) # non scaliamo NO2 e SO2 perchè sono le variabili target

            return df_sistemato, scaler


    def individuazione_correlazioni(self):
        matrice_correlazione = self.dataframe_sistemato.corr()
        print("***** MATRICE DI CORRELAZIONE *****", matrice_correlazione.to_string(), sep="\n")
        plt.figure(figsize=(12, 12))
        sns.heatmap(matrice_correlazione, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5)
        plt.xticks(rotation=30, ha="right")
        plt.title("Heatmap delle Correlazioni")
        plt.show()


    def regressione_lineare_semplice(self, target):
        y = self.dataframe_sistemato[[target]].values.reshape(-1, 1) #target
        x = self.dataframe_sistemato[["Population_Density"]].values.reshape(-1, 1) # regressore
        regressione = LinearRegression()
        regressione.fit(x, y)
        retta_regressione = regressione.predict(x)
        print("***** PUNTEGGIO MODELLO REGRESSIONE *****", regressione.score(x, y), sep="\n")

        col_index_pop = self.dataframe_sistemato.columns.get_loc("Population_Density")
        x_reali = (x * self.scaler.scale_[col_index_pop]) + self.scaler.mean_[col_index_pop]

        plt.scatter(x_reali, y, color="red", label = "Osservazioni", linewidths=1.5)  # s (dimensione puntini)
        plt.plot(x_reali, retta_regressione, color="blue", label="Regressione Lineare", linewidth=1.5)
        plt.title(f"Correlazione {target}-Densità poplazione")
        plt.xlabel("Population Density")
        plt.ylabel(target)
        plt.show()




modello = ModelloInquinamento("../dataset/pollution.csv")
modello.analisi_generali(modello.dataframe_sistemato)
# modello.analisi_valori_univoci(modello.dataframe)
# modello.analisi_indici_statistici(modello.dataframe_sistemato)
# modello.individuazione_outliers(modello.dataframe_sistemato, ["Air Quality"])