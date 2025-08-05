from modello_base import ModelloBase
import pandas as pd
from scipy.stats import chi2_contingency, spearmanr
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.decomposition import PCA # principal component analysis per raggruppare le variabili
from kneed import KneeLocator # ci serve per fornirci le indicazioni sul numero di cluster
import matplotlib.pyplot as plt # per confermare il numero di cluster attraverso un grafico
from sklearn.cluster import KMeans # il kmeans ha come obbiettivo quello di raggruppare i dati in k (n.) cluster basandosi sulla somiglianza delle osservazioni
import seaborn as sns

class ModelloBook(ModelloBase):

    def __init__(self, dataset_path):
        self.dataframe = pd.read_csv(dataset_path)
        # self.df_sistemato = self.sistemazione_dataframe()
        self.variabili_quantitative, self.variabili_categoriali, self.scaler, self.encoder, self.dataframe_sistemato = self.sistemazione_dataframe()
        self.pca, self.dataframe_ridotto = self.riduzione_dataframe()
        self.numero_cluster = self.individuazione_cluster()

    def sistemazione_dataframe(self):
        # df_sistemato = self.dataframe.copy()
        # df_sistemato = df_sistemato.rename(columns={"Name":"nome", "Author":"autore", "User Rating":"voto_medio", "Reviews":"num_recensioni", "Price":"prezzo", "Year":"anno", "Genre":"genere"})
        # df_sistemato['nome'] = df_sistemato['nome'].str.title()

        variabili_quantitative = ["User Rating", "Reviews", "Price", "Year"]
        variabili_categoriali = ["Author", "Genre"]
        scaler = StandardScaler()
        df_quantitative = pd.DataFrame(scaler.fit_transform(self.dataframe[variabili_quantitative]),
                                       columns=variabili_quantitative)
        encoder = OneHotEncoder(
            sparse_output=False)  # il parametro serve per ottenere un array invece che una matrice sparsa che andrebbe poi convertita
        df_categoriali = pd.DataFrame(encoder.fit_transform(self.dataframe[
                                                                variabili_categoriali]))  # in questo caso le colonne dobbiamo ottenerle successivamente perchè le colonne che otteniamo dopo il metodo sono diverse dalle originali
        df_categoriali.columns = encoder.get_feature_names_out(variabili_categoriali)  # aggiornamento nomi colonne
        # riunificazione in un nuovo dataframe
        df_sistemato = pd.concat([df_quantitative, df_categoriali], axis=1)  # axis =1 perchè le uniamo per colonna
        # return di vari elementi per il loro utilizzo
        return variabili_quantitative, variabili_categoriali, scaler, encoder, df_sistemato

    def correlazione_spearman(self, column, target):
        spearman_corr, p = spearmanr(self.dataframe[column],
                                     self.dataframe[target])  # p value va a darci una conferma di un ulteriore indice
        print(f"La correlazione di Spearman risultante tra {column} e {target} risulta pari a {spearman_corr}")
        print(f"Il p-value sulla correlazione di Spearman tra {column} e {target} risulta pari a {p}")

    def riduzione_dataframe(self):
        pca = PCA(n_components=2) # riduzione a 2 dimensioni
        df_ridotto = pd.DataFrame(pca.fit_transform(self.dataframe_sistemato), columns=["PC1", "PC2"]) # componente principale 1 e 2
        return pca, df_ridotto

# metodo per individuazione numero ottimale cluster
    def individuazione_cluster(self):
        inertia = [] # nella lista va la somma delle distanze quadrate tra osservazioni e loro specifico centroide (INERZIA)
        cluster_range = range(1, 11) # questa operazione viene eseguita un certo numero di volte (cluster range)
        for k in cluster_range: # k è convenzionale, sarebbe n. di volte
            kmeans = KMeans(n_clusters=k, random_state=42) # mantenere disordinamento casuale delle osservazioni costante
            kmeans.fit(self.dataframe_ridotto)
            inertia.append(kmeans.inertia_) # registrare somme distanze quadrate nella lista
        # analisi numero ottimale cluster con strumento automatico
        knee_locator = KneeLocator(cluster_range, inertia, curve="convex", direction="decreasing") # ogni volta che aumenta k l'inerzia diminuisce (più centroidi mettiamo più i punti sono vicini); il kneelocator identifica il punto di ginocchio (valore di k in cui il valore dell'inerzia diventa meno significativa, quindi più bassa e lì capiamo che il numero di cluster è ottimale)
        numero_ottimale_cluster = knee_locator.knee
        print(f"Numero ottimale cluster rilevato da KneeLocator: {numero_ottimale_cluster}")
        # conferma del numero ottimale cluster mediante "grafico a ginocchio"
        plt.figure(figsize=(10, 6))
        plt.plot(cluster_range, inertia, marker="o") # gli stessi che passo al kneelocator
        plt.xlabel("Numero Cluster")
        plt.ylabel("Inertia")
        plt.title("Metodo Elbow per selezione numero ottimale cluster")
        plt.show()
        return numero_ottimale_cluster



modello = ModelloBook("../dataset/book_data.csv")
# print(modello.df_sistemato.head().to_string())
# print(modello.df_sistemato.groupby("nome").count().sort_values("autore", ascending=False).to_string())
# modello.analisi_generali(modello.dataframe)
# colonne_da_droppare = ["Name", "Author", "Year", "Genre"]
# modello.analisi_valori_univoci(modello.df_sistemato)
# modello.individuazione_outliers(modello.dataframe, colonne_da_droppare)