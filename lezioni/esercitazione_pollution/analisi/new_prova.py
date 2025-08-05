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
            df_sistemato["Air Quality"] = df_sistemato["Air Quality"].map({"Poor":0, "Moderate":1})

            colonne_da_scalare = df_sistemato.drop(["Air Quality"], axis=1)
            scaler = StandardScaler()
            colonne_scalate = scaler.fit_transform(colonne_da_scalare)
            df_scalato = pd.DataFrame(colonne_scalate, columns=colonne_da_scalare.columns, index=df_sistemato.index)
            df_sistemato = pd.concat([df_scalato, df_sistemato["Air Quality"]], axis=1)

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
        # definizione target e regressore; il target è sempre posizionato sulla y
        y = self.dataframe_sistemato[[target]].values.reshape(-1, 1)  # target
        # partiamo dal df sistemato e sulla y prendiamo il prezzo; andiamo a usare uno strumento già confezionato di tipo linear regression; lavora con array numpy bidimensionali - devo mettere la coppia di parentesi quadre perchè altrimenti avrei una struttura unidimensionale e non b (dataframe); values - conversione da df ad array numpy; reshape -1, 1 ci evita errori nel caso in cui ci fosse una singola osservazione in una delle colonne presenti, così manterremmo la struttura comunque bidimensionale anche in una situazione del genere
        x = self.dataframe_sistemato[["Population_Density"]].values.reshape(-1, 1)  # regressore
        # creazione e addestramento (semplificato) del modello di regressione
        regressione = LinearRegression()  # costruisco un oggetto di tipo linea regression
        regressione.fit(x, y)  # usa x per predire la y (prezzo vendita)
        # ottenimento punteggio del modello (prima di farne il grafico); se siamo vicino ad 1 il modello è ok
        print("***** PUNTEGGIO MODELLO REGRESSIONE *****", regressione.score(x, y), sep="\n")
        # ottenimento retta di regressione
        retta_regressione = regressione.predict(x)
        # reinversione valori standardizzati colonna Superficie_mq
        col_index = self.dataframe_sistemato.columns.get_loc("Population_Density")  # otteniamo indice colonna
        x_reali = (x * self.scaler.scale_[col_index]) + self.scaler.mean_[col_index]  # formula inversa di standardizzazione

        # grafico del modello
        plt.scatter(x_reali, y, label="Osservazioni", s=3, color="blue")  # s (dimensione puntini)
        plt.plot(x_reali, retta_regressione, color="red", label="Regressione Lineare", linewidth=1.1)
        plt.title(f"Regressione Lineare tra {target} e Densità Popolazione")
        plt.xlabel("Population Density")
        plt.ylabel(target)
        plt.show()


modello = ModelloInquinamento("../dataset/pollution.csv")
modello.analisi_generali(modello.dataframe_sistemato)