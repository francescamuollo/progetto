from modello_base import ModelloBase
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import Perceptron
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import seaborn as sns # ci da la heatmap
import joblib # per esportazione del modello

class ModelloIris(ModelloBase):
    def __init__(self, dataset_path): # dataset_path è il percorso che punta al file
        self.dataframe = pd.read_csv(dataset_path)
        self.scaler, self.modello_classificazione = self.classificazione()

    # metodo per generazione modello di classificazione Perceptron
    # Perceptron si corregge automaticamente nel corso del lavoro; controlla se l'etichetta sia messa bene e se non è messa bene cerca di arrivare al massimo possibile
    def classificazione(self):
        # suddivisione dataframe in variabili e target; il Perceptron non ha bisogno di lavorare con dati bidimensionali (quindi parentesi quadre ecc)
        y = self.dataframe["class"] # target
        x = self.dataframe.drop(columns=["class"], axis=1) # qui abbiamo tutte le colonne tranne class
        # suddivisione delle osservazioni in addestramento e test (in questo caso 70% addestramento e 30% test perchè ci sono poche osservazioni)
        x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.3, random_state=42)
        # standardizzazione dei valori delle variabili (per vedere se l'accuratezza del modello migliora); come detto più sotto separo train e test per avere risultati più accurati e vicini ai dati reali
        scaler = StandardScaler() # la target è sempre esclusa dalla standardizzazione
        x_train = scaler.fit_transform(x_train) # fit transform decide modalità e indici di standardizzazione per il train
        x_test = scaler.transform(x_test) # riapplicate modalità di standardizzazione (gli indici non sono calcolati quindi sull'intero dataframe, ma solo sul train)

        # creazione e addestramento del modello di classificazione
        classificazione = Perceptron() # costruiamo un oggetto di tipo perceptron; sto invocando un metodo di inizializzazione per la classe Perceptron
        classificazione.fit(x_train, y_train)
        # predizioni del modello
        predizioni = classificazione.predict(x_test) # a questo punto deve andare a registrare le y sulla base delle predizioni
        # valutazione del modello
        print("***** VALUTAZIONE MODELLO CLASSIFICAZIONE *****")
        print(f"L'accuratezza delle predizioni del modello è pari a: {accuracy_score(y_test, predizioni)}")
        print("Il report di classificazione del modello è pari a:", classification_report(y_test, predizioni), sep="\n")
        # SPIEGAZIONE DEL RISULTATO
        # 81% (0.81) non è il massimo per una classificazione (sopra il 90% è un buon modello)
        # abbiamo le 3 classi; PRECISION: il modello non assegna mai una determinata classe a un fiore che non ne fa parte (se ha valore 1)
        #RECALL: se ha un valore pari a 1, ogni volta che il modello trova un esemplare di una classe lo riconosce
        # f1 score equilibrio fra precision e recall
        # Nel nostro caso iris setosa è perfetto; ogni volta che trova un iris setosa lo riclassifica in questa classe e assegna l'etichetta corretta
        # iris versicolor quando il modello incontra questo fiore lo riconosce ma alcune volte assegna questa classe a dei fiori che non ne fanno parte (0.65 precisione)
        # iris virginica va male, ogni volta che incontra questo fiore non lo classifica correttamente e non classifica mai questa classe a dei fiori che non ne fanno parte perchè ha paura di sbagliare e nel dubbio quindi non la assegna (infatti recall ha 0.47, il che significa che non assegna a fiori che non fanno parte ma NON ASSEGNA NEANCHE A FIORI CHE NE FANNO PARTE)
        # dataleackage: il modello che ci da dei dati standardizzati lavora bene sui dati di train e test ma fa fatica ad adattarsi sui dati reali
        # dataleackage: il modello lavora bene sui dati di train e test, che presumibilmente sono stati standardizzati insieme. Questo significa che il modello ha "visto" la distribuzione statistica dell'intero dataset (train + test) durante la fase di standardizzazione. Di conseguenza, il modello impara a riconoscere pattern specifici di quel particolare dataset standardizzato, inclusi eventuali rumori o anomalie.
        #
        # Quando il modello viene applicato a dati reali, che potrebbero avere una distribuzione statistica diversa, le prestazioni peggiorano. Questo perché il modello non è stato addestrato per generalizzare su dati con caratteristiche diverse da quelli di train e test
        # COME RISOLVERE DATALEACKAGE: Standardizzazione separata: Standardizza i dati di train e test separatamente. In questo modo, il modello non avrà accesso alle informazioni del set di test durante l'addestramento.

        # matrice predizioni del modello
        matrice_predizioni = confusion_matrix(y_test, predizioni)
        print("***** MATRICE PREDIZIONI *****", matrice_predizioni, sep="\n")
        # LETTURA MATRICE PREDIZIONI: 42 (fiori iris setosa); i due zeri vicini indicano che non è mai stato classificato nè come versicolor nè come virginica
        # versicolor: 43 volte ok; mai come setosa ma 3 volte come virginica
        # virginica: 46 ok; mai come setosa, 1 volta come versicolor

        # generazione heatmap matrice predizioni (per vederla più carina)
        plt.figure(figsize=(8, 6))
        sns.heatmap(matrice_predizioni, annot=True, fmt="d", cmap="Blues", xticklabels=classificazione.classes_,
                    yticklabels=classificazione.classes_, cbar=False) # estrae le classi che ha usato il modello; cbar False toglie la barra
        plt.title("Matrice Predizioni")
        plt.xlabel("Classi Predette", fontsize=12)
        plt.ylabel("Classi Reali", fontsize=12)
        plt.show()
        # generazione grafico di distribuzione predizioni
        self.grafico_predizioni(matrice_predizioni)
        return scaler, classificazione

    # metodo per generare un grafico delle predizioni
    @staticmethod # no istanza perchè non ha bisogno di self
    def grafico_predizioni(matrice_predizioni): # ha bisogno di matrice predizioni per elaborare il grafico
        plt.bar([0, 1.4, 2.8], matrice_predizioni[:,0], width=0.4, label="setosa", color="blue")
        plt.bar([0.4, 1.8, 3.2], matrice_predizioni[:, 1], width=0.4, label="versicolor", color="green") #,1 prendo i valori della seconda colonna
        plt.bar([0.8, 2.2, 3.6], matrice_predizioni[:, 2], width=0.4, label="versicolor", color="red")
        plt.xticks([0, 1.8, 3.6], ["setosa", "versicolor", "virginica"]) # barre delle predizioni corrette
        plt.xlabel("Specie")
        plt.ylabel("Numero di Predizioni")
        plt.legend()
        plt.show()
        # vado a richiamare il grafico nel def classificazione

    # metodo per esportazione su file modello e scaler
    def esportazione(self): # modello e scaler devono essere salvati su file distinti
        joblib.dump(self.modello_classificazione, "../modelli/modello_iris.joblib")
        joblib.dump(self.scaler, "../modelli/scaler_iris.joblib") # .joblib è l'estensione


# utilizzo modello
modello = ModelloIris("../dataset/data_06.csv")
# modello.analisi_generali(modello.dataframe)
# modello.analisi_valori_univoci(modello.dataframe, ["sepal_length", "sepal_width", "petal_length", "petal_width"])
# modello.analisi_indici_statistici(modello.dataframe) # le variabili non numeriche vengono AUTOMATICAMENTE ESCLUSE
# se media e mediana divergono potremmo riscontrare outliers (ma non per forza)
# modello.individuazione_outliers(modello.dataframe, ["class"])
# INDIVIDUAZIONE OUTLIERS: bisogna droppare necessariamente le colonne con tipi dato object/stringhe
modello.esportazione()