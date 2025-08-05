from modello_base import ModelloBase
import pandas as pd
import numpy as np
from datetime import datetime
from sklearn.preprocessing import StandardScaler
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import pearsonr
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error # ritornano errore medio assoluto ed errore quadratico medio

class ModelloHousing(ModelloBase):

    # metodo di inizializzazione
    def __init__(self, dataset_path):
        self.dataframe = pd.read_csv(dataset_path)
        self.dataframe_sistemato, self.scaler = self.sistemazione_dataframe() # ulteriore attributo self.scaler quando decido di eliminare la standardizzazione per riconvertire a valori originali
        # self.individuazione_correlazioni()
        # self.regressione_lineare_semplice()
        self.regressione = self.regressione_lineare_multipla() # Quando fai questa assegnazione, stai dicendo che il risultato del metodo regressione_lineare_multipla() deve essere salvato nella variabile di istanza regressione. Quindi, dopo l'inizializzazione dell'oggetto, puoi usare self.regressione per fare riferimento al modello di regressione creato

# la regressione lineare non si fa sulle CATEGORIALI ma sulle QUANTITATIVE
# ai modello di regr lin gli outliers danno fastidio
# nel nostro dataset possiamo notare che media e mediana su molte variabili sono molto vicine eccetto su distanza metro e distanza tangenziale (dove gli outliers sono piu alti); gli outliers danno fastidio quando superano il 10/15% delle osservazioni, quindi non in questo caso. Però facciamo qualcosa per vedere come funziona

    # metodo di sistemazione dataframe
    def sistemazione_dataframe(self):
        # 1. copia del dataframe
        df_sistemato = self.dataframe.copy()
        # come detto prima sistemo gli outliers di distanza metro e distanza tangenziale
        # in una situazione reale devo fare delle prove con drop e sostituzione e vedere cosa va meglio; in questo caso con la mediana alteriamo significativamente le osservazioni; posso individuare valori limite (ciò che non è outliers) e sostituire gli outliers con i valori limite
        # 2. sostituzione outlier con i loro stessi limiti
        colonne_con_outliers = ["Distanza_Metro_m", "Distanza_Tangenziale_m"]
        for col in colonne_con_outliers:
            q1 = df_sistemato[col].quantile(0.25)
            q3 = df_sistemato[col].quantile(0.75)
            iqr = q3 - q1
            limite_inferiore = q1 - 1.5 * iqr
            limite_superiore = q3 + 1.5 * iqr
            df_sistemato[col] = np.where(df_sistemato[col] < limite_inferiore, limite_inferiore, df_sistemato[col]) # stiamo dicendo di effettuare una sostituzione con tutti i valori che sono sotto al valore limite individuato per gli outliers; se il valore è sotto metto , limite_inferiore, altrimenti df_sistemato [col] (ultimi due parametri)
            df_sistemato[col] = np.where(df_sistemato[col] > limite_superiore, limite_superiore, df_sistemato[col])
            # np.where verifica la condizione su ogni elemento dell'array, e in base al risultato della condizione (vero o falso), restituisce il valore indicato per ciascun caso

        # 3. sostituzione colonna Anno_Costruzione con colonna Età_Immobile
        df_sistemato["Età_Immobile"] = datetime.now().year - df_sistemato["Anno_Costruzione"] # calcolo in dinamico l'anno in cui viene usato il modello e tolgo l'anno di costruzione per ottenere quanti anni fa è stato costruito; creo una nuova colonna in cui metto il nuovo valore, quindi successivamente droppo quella vecchia
        df_sistemato = df_sistemato.drop(["Anno_Costruzione"], axis=1)
        # abbiamo grandezze differenti sui valori (mq, metri, decibel ecc) quindi dobbiamo effettuare un'operazione di confrontabilità; abbiamo due opzioni: 1. normalizzazione: scalare i valori tenendoli in un range 0-1; 2. standardizzazione: scalare i valori usando degli indici statistici (quindi senza range predefinito); la standardizzazione viene maggiormente utilizzata per il machine learning
        # numero camere, piano e numero bagni li lasciamo così perchè sono variabili quantitative ma discrete (quindi potrebbero essere considerate categoriali); influiscono però sul prezzo di vendita quindi standardizziamo anche loro
        # prezzo è l'unica variabile che lasciamo così
        # 4. scaling colonne variabili
        colonne_da_scalare =  df_sistemato.drop(["Prezzo_Vendita"], axis=1)
        scaler = StandardScaler() # parentesi perchè stiamo costruendo un oggetto istanza di una classe che si chiama standardscaler e che prenderà gli oggetti delle colonne e li standardizza
        colonne_scalate = scaler.fit_transform(colonne_da_scalare)
        df_scalato = pd.DataFrame(colonne_scalate, columns=colonne_da_scalare.columns)
        df_sistemato = pd.concat([df_scalato, df_sistemato["Prezzo_Vendita"]], axis=1) # concat concatena i dataframe
# la standardizzazione è eseguita in modo che la media sia 0 e la deviazione standard sia 1
# eseguendo questa operazione gli outliers potrebbero tornare, ma a noi non interessa, li abbiamo già sistemati quindi li lasciamo così
        # per tornare alla misura originale senza standardizzazione devo agire sulla standardizzazione originale, quindi aggiungo scaler nel return e self.scaler nel def __init__; successivamente torno alla def della regressione lineare e eseguo operazione inversa della standardizzazione (scendi per vedere)
        return df_sistemato, scaler

    # metodo per individuazione delle correlazioni
    def individuazione_correlazioni(self):
        matrice_correlazione = self.dataframe_sistemato.corr()
        print("***** MATRICE DI CORRELAZIONE *****", matrice_correlazione.to_string(), sep="\n")
        # la correlazione di Pearson va da -1 a 1: da 0 a -0.3/0.3 la correlazione è molto debole; da 0,3 a 0,5 è debole; da 0,5 a 0,7 moderata; da 0,7 a 0,9 forte; da 0,9 a 1 molto forte (1 non si raggiunge praticamente mai)
        # la diagonale è sempre a 1 perchè stiamo mettendo in correlazione una variabile con sè stessa
        # generazione heatmap correlazioni ( per visualizzarle meglio )
        plt.figure(figsize=(12, 12)) #figura quadrata
        sns.heatmap(matrice_correlazione, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5) #annot true ci permette di visualizzare i valori; con cmap si inseriscono stringhe che danno una sorta di stile al grafico
        plt.xticks(rotation=30, ha="right") # inclina le label di 30 gradi e le allinea sulla destra
        plt.title("Heatmap delle Correlazioni")
        plt.show()
        # controllo delle correlazioni
        self.verifica_correlazioni()

    # metodo per conferma correlazione variabili
    def verifica_correlazioni(self):
        # predisposizione dizionario per informazioni
        risultati_verifica = {
            "variabile": [], #nella lista nomi che andiamo a correlare con prezzo di vendita
            "correlazione": [],
            "p-value": [],
            "p-value-ns": []
        }
        # popolamento dizionario
        for col in self.dataframe_sistemato.columns:
            if col != "Prezzo_Vendita":
                corr, p = pearsonr(self.dataframe_sistemato[col], self.dataframe_sistemato["Prezzo_Vendita"])
                risultati_verifica["variabile"].append(col)
                risultati_verifica["correlazione"].append(corr)
                risultati_verifica["p-value"].append(p)
                risultati_verifica["p-value-ns"].append(format(p, ".53f"))
        # trasformazione dizionario in dataframe
        df_correlazione = pd.DataFrame(risultati_verifica)
        print("***** CORRELAZIONI VARIABILI-TARGET *****", df_correlazione.to_string(), sep="\n")
        # verifica correlazioni non è indispensabile

    # metodo per determinare regressione lineare semplice tra Superficie_mq e Prezzo_Vendita
    def regressione_lineare_semplice(self):
        # definizione target e regressore; il target è sempre posizionato sulla y
        y = self.dataframe_sistemato[["Prezzo_Vendita"]].values.reshape(-1, 1) #target
        # partiamo dal df sistemato e sulla y prendiamo il prezzo; andiamo a usare uno strumento già confezionato di tipo linear regression; lavora con array numpy bidimensionali - devo mettere la coppia di parentesi quadre perchè altrimenti avrei una struttura unidimensionale e non b (dataframe); values - conversione da df ad array numpy; reshape -1, 1 ci evita errori nel caso in cui ci fosse una singola osservazione in una delle colonne presenti, così manterremmo la struttura comunque bidimensionale anche in una situazione del genere
        x = self.dataframe_sistemato[["Superficie_mq"]].values.reshape(-1, 1) # regressore
        # creazione e addestramento (semplificato) del modello di regressione
        regressione = LinearRegression() # costruisco un oggetto di tipo linea regression
        regressione.fit(x, y) # usa x per predire la y (prezzo vendita)
        # ottenimento punteggio del modello (prima di farne il grafico); se siamo vicino ad 1 il modello è ok
        print("***** PUNTEGGIO MODELLO REGRESSIONE *****", regressione.score(x, y), sep="\n")
        # ottenimento retta di regressione
        retta_regressione = regressione.predict(x)
        # reinversione valori standardizzati colonna Superficie_mq
        col_index = self.dataframe_sistemato.columns.get_loc("Superficie_mq") # otteniamo indice colonna
        x_reali = (x * self.scaler.scale_[col_index]) + self.scaler.mean_[col_index] # formula inversa di standardizzazione

        # grafico del modello
        plt.scatter(x_reali, y, label="Osservazioni", s=3, color="blue") #s (dimensione puntini)
        plt.plot(x_reali, retta_regressione, color="red", label="Regressione Lineare", linewidth=1.1)
        plt.title("Regressione Lineare tra Superficie e Prezzo Vendita")
        plt.xlabel("Superficie in (mq)")
        plt.ylabel("Prezzi Vendita(Euro)")
        plt.show()

    # metodo per determinare regressione lineare multipla e ottenere modello predittivo
    def regressione_lineare_multipla(self):
        # definizione di target e regressori (come nel primo esercizio)
        regressori = self.dataframe_sistemato.drop(["Prezzo_Vendita"], axis=1).columns #teniamo tutte le colonne del dataframe eccetto il target (.columns perchè devo partire dalle colonne)
        y = self.dataframe_sistemato[["Prezzo_Vendita"]].values.reshape(-1, 1) # target forzato ad essere bidimensionale
        x = self.dataframe_sistemato[regressori] # regressori - abbiamo già una struttura bidimensionale avendo diverse colonne
        # suddivisione delle osservazioni del dataframe in una parte dedicata all'addestramento e un'altra dedicata al test; prendiamo quindi tutte le osservazioni (2000) e una parte la destiniamo all'addestramento vero e proprio e l'altra che effettua subito un test di validità
        # quando abbiamo dataset molto grandi (decine di migliaia), si suddivide: 90% addestramento - 10% test; quando abbiamo dataset molto piccoli si effettua una suddivisione 70 % addestramento e 30% test; in questo caso (una via di mezzo) possiamo fare 80% addestramento e 20% test
        # importo funzione from sklearn.model_selection import train_test_split
        x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42) # vengono mescolate le osservazioni in x e y, però bisogna fare in modo che il disordinamento avvenga secondo un certo criterio (uguale in tutte le fasi), per questo 42 (potremmo mettere qualsiasi numero ma 42 è una convenzione)
        # creazione e addestramento del modello di regressione
        regressione = LinearRegression()
        regressione.fit(x_train, y_train) # passiamo x e y dedicate all'addestramento
        # predizioni del modello
        y_pred_train = regressione.predict(x_train) # vai a fare la regressione quando ti passo x_train
        y_pred_test = regressione.predict(x_test)
        # valutazione del modello
        print("***** VALUTAZIONE MODELLO REGRESSIONE *****")
        print(f"Punteggio del modello (test): {regressione.score(x_test, y_test):.4f}")
        print(f"Punteggio del modello (train): {regressione.score(x_train, y_train):.4f}")
        print(f"Errore Assoluto Medio (test): {mean_absolute_error(y_test, y_pred_test):.2f} Euro") # errore assoluto medio: errore tra valori reali e valori predetti
        print(f"Errore Assoluto Medio (train): {mean_absolute_error(y_train, y_pred_train):.2f} Euro")
        print(f"Errore Quadratico Medio (test): {np.sqrt(mean_squared_error(y_test, y_pred_test)):.2f} Euro") # distanza tra osservazioni e retta; info sulla validità del modello
        print(f"Errore Quadratico Medio (train): {np.sqrt(mean_squared_error(y_train, y_pred_train)):.2f} Euro")
# se train e test fossero molto divergenti avremmo dei problemi (siamo in overfitting)
# errore assoluto medio è conforme tra test e train (3600 e 3445) - il valore medio degli immobili osservati è ben più alto (centinaia di migliaia di euro) quindi non male
# errore quadratico medio più alto ma ben al di sotto del valore medio degli immobili
# quindi questo è un buon modello
        # genero a questo punto un istogramma distribuzione errori di predizione (fase test poichè più rappresentativi)
        errori = y_test.flatten() - y_pred_test.flatten() #riconversione a strutture unidimensionali per calcolare differenza tra reali e predizioni sulla y in fase di test (differenza tra prezzi reali e predetti)
        plt.figure(figsize=(10, 6))
        plt.hist(errori, bins=50, color="red", alpha=0.7, edgecolor="black") # intervallo per suddivisione dati - più è basso il valore più le barre sono larghe; alpha: trasparenza; edgecolor: contorno delle barre
        plt.axvline(x=0, color="blue", linestyle="dashed", linewidth=1.5) # linea verticale in corrispondenza del valore 0 (sullo 0 ci sono le predizioni corrette e poi da una parte modello sbagliato perchè ha sovrastimato l'immobile (sinistra dello 0) e dall'altra sbagliato perchp ha sottostimato l'immobile) (destra dello zero); x=0 è assenza di errore;
        # dashed significa tratteggiato;
        # linewidth significa spessore linea
        plt.title("Distribuzione Errori di Predizione")
        plt.xlabel("Errore (Prezzo Reale - Prezzo Predetto) in Euro")
        plt.ylabel("Numero di Immobili")
        plt.show()
        # barra più alta è sullo 0; gli errori grossi che ha commesso il modello sono relativamente pochi
        return regressione

    # metodo per predire il valore di un immobile (partendo dai suoi dati)
    def predizione_valore(self, immobile):
        # creazione DataFrame per un nuovo immobile
        df_immobile = pd.DataFrame([immobile]) # è una singola osservazione ma ho comunque bisogno di una struttura bidimensionale
        # standardizzazione variabili mediante scaler utilizzato per il modello
        df_immobile_scalato = self.scaler.transform(df_immobile)
        df_immobile_scalato = pd.DataFrame(df_immobile_scalato, columns=df_immobile.columns) # per riassegnare nomi
        # predizione del prezzo mediante il modello addestrato
        prezzo_predetto = self.regressione.predict(df_immobile_scalato)[0][0]
        # PERCHE' [0][0] ? Il primo 0 fa riferimento alla prima riga dell'array 2D restituito dal modello. Poiché probabilmente stai prevedendo solo un immobile, questa sarà l'unica riga del risultato
        # [0] (il secondo indice): Questo fa riferimento alla prima colonna della riga. Di solito, la previsione di un modello di regressione lineare è un singolo valore per ogni osservazione. Quindi, in questo caso, il risultato di predict() è una matrice 1x1 (una riga con una colonna), e [0][0] estrae quel singolo valore, cioè il prezzo predetto per l'immobile.
        # stampa risultato
        print(f"***** Prezzo Predetto per il nuovo immobile: {prezzo_predetto:.2f} Euro *****")


# utilizzo modello
modello = ModelloHousing("../dataset/data_05.csv")
# modello.analisi_generali(modello.dataframe_sistemato)
# modello.analisi_indici_statistici(modello.dataframe_sistemato)
# modello.individuazione_outliers(modello.dataframe_sistemato)

# predizione prezzo per nuovo immobile
nuovo_immobile = {
    "Superficie_mq": 85,
    "Num_Camere": 3,
    "Num_Bagni": 2,
    "Piano": 4,
    "Distanza_Metro_m": 500,
    "Rumorosita_Area_dB": 45,
    "Distanza_Tangenziale_m": 2500,
    "Età_Immobile": 20
}
modello.predizione_valore(nuovo_immobile)