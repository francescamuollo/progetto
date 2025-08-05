# KAGGLE
from scipy.cluster.vq import kmeans

from modello_base import ModelloBase
import pandas as pd
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.decomposition import PCA # principal component analysis per raggruppare le variabili
from kneed import KneeLocator # ci serve per fornirci le indicazioni sul numero di cluster
import matplotlib.pyplot as plt # per confermare il numero di cluster attraverso un grafico
from sklearn.cluster import KMeans # il kmeans ha come obbiettivo quello di raggruppare i dati in k (n.) cluster basandosi sulla somiglianza delle osservazioni
import seaborn as sns


class ModelloHeart(ModelloBase):

    def __init__(self, dataset_path):
        self.dataframe = pd.read_csv(dataset_path)
        self.variabili_quantitative, self.variabili_categoriali, self.scaler, self.encoder, self.dataframe_sistemato = self.sistemazione_dataframe()
        self.pca, self.dataframe_ridotto = self.riduzione_dataframe()
        self.numero_cluster = self.individuazione_cluster()
        self.livelli_rischio = {0: "Basso", 1: "Medio", 2: "Alto"}
        self.modello_clustering = self.clustering()
        self.grafico_cluster()

    # metodo di sistemazione del dataframe
    def sistemazione_dataframe(self):
        # salvo casi estremi per il clustering non si droppa niente perchè ogni colonna contribuisce al raggruppamento
        # separo innanzitutto quantitative e categoriali
        variabili_quantitative = ["age", "trestbps", "chol", "thalach", "oldpeak", "ca"]
        variabili_categoriali = ["sex", "cp", "fbs", "restecg", "exang", "slope", "thal"]
        # standardizzazione delle sole variabili quantitative
        scaler = StandardScaler()
        df_quantitative = pd.DataFrame(scaler.fit_transform(self.dataframe[variabili_quantitative]), columns=variabili_quantitative) #scaliamo tutte le variabili quantitative del df (scaler.fit transform); con columns= recuperiamo i nomi delle colonne standardizzate
        # one-hot-encoding delle sole variabili categoriali - per fare in modo che l'algoritmo funzioni bene, per ad esempio GENERE vengono realizzate due colonne (colonne dammi?) una sarà dedicata a genere M e l'altra a genere F e viene droppata la colonna originale
        encoder = OneHotEncoder(sparse_output=False) # il parametro serve per ottenere un array invece che una matrice sparsa che andrebbe poi convertita
        df_categoriali = pd.DataFrame(encoder.fit_transform(self.dataframe[variabili_categoriali])) # in questo caso le colonne dobbiamo ottenerle successivamente perchè le colonne che otteniamo dopo il metodo sono diverse dalle originali
        df_categoriali.columns = encoder.get_feature_names_out(variabili_categoriali) # aggiornamento nomi colonne
        # riunificazione in un nuovo dataframe
        df_sistemato = pd.concat([df_quantitative, df_categoriali], axis=1) # axis =1 perchè le uniamo per colonna
        # return di vari elementi per il loro utilizzo
        return variabili_quantitative, variabili_categoriali, scaler, encoder, df_sistemato

    # metodo di riduzione della dimensionalità del dataframe
    # metodo: vengono individuati di solito 2 gruppi di variabili che per motivi vaghi andranno a dare un peso al clustering (non lavora più sulle variabili ma su questi 2 grandi gruppi); così sia la computazione che la rappresentazione grafica diventeranno più semplici
    def riduzione_dataframe(self):
        pca = PCA(n_components=2) # riduzione a 2 dimensioni
        df_ridotto = pd.DataFrame(pca.fit_transform(self.dataframe_sistemato), columns=["PC1", "PC2"]) # componente principale 1 e 2
        return pca, df_ridotto
        # i valori che ne escono sono raggruppamenti effettuati sui valori delle varie variabili; le colonne sono state raggruppate secondo uguaglianze specifiche ed effettuate operazioni di trasformazione/somma dei valori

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
        # all'interno del grafico i punti rappresentano i numeri dei cluster; il numero ottimale si individua quando la differenza di inertia cambiando da un cluster all'altro cala formando la forma di un ginocchio (in questo caso sul terzo punto, come confermato dal kneelocator)
        # i cluster rappresentano i gradi di rischio per problemi cardiaci

    # metodo per il clustering delle osservazioni
    def clustering(self):
        # creazione e addestramento del modello (aggiunta al dataframe una nuova colonna con n° del cluster assegnato a quella specifica osservazione)
        kmeans = KMeans(n_clusters=self.numero_cluster, random_state=42)
        self.dataframe_ridotto["Cluster"] = kmeans.fit_predict(self.dataframe_ridotto) # abbiamo aggiunto claster al dataframe ridotto assegnando alle osservazioni il numero assegnato dal modello
        # con questo tipo di algoritmo addestramento e predizione sono una fase unitaria
        # aggiunta nuova colonna al dataframe per sostituzione n° cluster con etichetta testuale (1, 2, 3 si capisce poco)
        self.dataframe_ridotto["Rischio"] = self.dataframe_ridotto["Cluster"].map(self.livelli_rischio)
        # conversione colonna Rischio in tipo categorico ordinato (livello Basso < Medio < Alto)
        ordine_rischio = [self.livelli_rischio[key] for key in sorted(self.livelli_rischio.keys())] # estraiamo chiavi, effettuiamo ordinamento e per ogni chiave estraiamo il valore (otteniamo una struttura ordinata sulla base dei valori)
        self.dataframe_ridotto["Rischio"] = pd.Categorical(self.dataframe_ridotto["Rischio"], categories=ordine_rischio, ordered=True) # pandas mette a disposizione oggetto categorical per andare a definire uno specifico ordinamento (ordered=True significa secondo ordinamento)

        return kmeans

    # metodo per visualizzazione dei cluster in un grafico
    def grafico_cluster(self, paziente=None): #consente di invocare il metodo cluster da __init__ senza necessità di passare qualcosa
        plt.figure(figsize=(14, 10))
        # visualizzazione delle osservazioni
        sns.scatterplot(data=self.dataframe_ridotto, x="PC1", y="PC2", hue="Rischio", palette="viridis", style="Rischio", s=100, alpha=0.7) # hue crea colori diversi per ogni categoria della colonna rischio; style stessa cosa ma non colori diversi bensì marker
        # visualizzazione centroidi
        centroidi = self.modello_clustering.cluster_centers_
        plt.scatter(centroidi[:,0], centroidi[:,1], c="black", marker="o", s=300, label="Centroidi") # 0:x, 1:y / s = spessore
        # visualizzazione del nuovo paziente (se presente)
        if not paziente is None: # se c'è un valore che non è quello di default(None)
            plt.scatter(paziente["PC1"], paziente["PC2"], c="red", s=200, marker="X", label="Nuovo Paziente") # lo posizioniamo con le sue coordinate

        # indicazioni testuali
        plt.title("Distribuzione pazienti per livelli di rischio cardiaco")
        plt.xlabel("PC1")
        plt.ylabel("PC2")
        plt.legend(title="Livello di Rischio")
        plt.show()

    # metodo per valutazione livelli di rischio di un nuovo paziente
    def valutazione_paziente(self, dati_paziente):
        # costruzione dataframe nuovo paziente
        df_paziente = pd.DataFrame([dati_paziente]) # singola osservazione quindi mettiamo quadre per creare dataframe
        # standardizzazione variabili quantitative poichè sennò i dati che arrivano sono come quelli originali
        df_paziente_quant = pd.DataFrame(self.scaler.transform(df_paziente[self.variabili_quantitative]), columns=self.variabili_quantitative)
        # one-hot encoding variabili categoriali del nuovo paziente
        df_paziente_cat = pd.DataFrame(self.encoder.transform(df_paziente[self.variabili_categoriali]))
        df_paziente_cat.columns = self.encoder.get_feature_names_out(self.variabili_categoriali)
        # riunificazione dataframe
        df_paziente_sistemato = pd.concat([df_paziente_quant, df_paziente_cat], axis=1)
        # riduzione dimensionale (il dataframe deve essere nelle stesse condizioni su cui ha lavorato il modello)
        df_paziente_ridotto = pd.DataFrame(self.pca.transform(df_paziente_sistemato), columns=["PC1", "PC2"])
        # predizione del cluster (estrazione dell'unico valore cluster presente nell'array - [0])
        cluster = self.modello_clustering.predict(df_paziente_ridotto)[0]
        livello_rischio = self.livelli_rischio[cluster]
        print(f"Livello Rischio Paziente: {livello_rischio}")
        # invocazione metodo per visualizzazione nel grafico
        self.grafico_cluster(df_paziente_ridotto)

# utilizzo modello
modello = ModelloHeart("../dataset/data_07.csv")
# modello.analisi_generali(modello.dataframe_ridotto)
# modello.analisi_valori_univoci(modello.dataframe, ["age", "trestbps", "chol", "thalach", "oldpeak"])
# da 5 valori in su quantitative; sotto categoriali - quindi ca lo consideriamo quantitativo
# modello.analisi_indici_statistici(modello.dataframe)
# modello.individuazione_outliers(modello.dataframe, ["sex", "cp", "fbs", "restecg", "exang", "slope", "thal"])
# ca è quello messo peggio ma avendo solo 5 valori lo lascio così come è

# predizione nuovo paziente
nuovo_paziente = {
    "age": 55,
    "sex": 1,
    "cp": 2,
    "trestbps": 130,
    "chol": 250,
    "fbs": 0,
    "restecg": 1,
    "thalach": 150,
    "exang": 0,
    "oldpeak": 1.5,
    "slope": 1,
    "ca": 0,
    "thal": 2
}
modello.valutazione_paziente(nuovo_paziente)
