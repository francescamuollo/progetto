import pandas as pd
import matplotlib.pyplot as plt


# funzione per ottenimento informazioni generali
def analisi_generali(df):
    print("Dataframe completo:", df.to_string(), sep="\n") #to string ci consente di avere una rappresentazione testuale completa
    print("Prime cinque osservazioni:", df.head().to_string(), sep="\n") # indice 0-4: se non passiamo niente stampa di default prime 5, senno si passa un numero diverso tra le parentesi delle osservazioni che si vogliono
    print("Ultime cinque osservazioni:", df.tail().to_string(), sep="\n")
    print("Informazioni generali dataframe:")
    df.info() # ci da informazioni generali sul dataframe: # 18 non null significa che abbiamo 18 valori validi (e quindi 2 mancanti)
    # object = stringhe

# funzione per effettuare un analisi delle singole colonne (variabili)
def scomposizione_dataframe_colonne(df):
    print("Scomposizione in Colonne")
    for colonna in df.columns:
        print(f"Colonna {colonna}:", df[colonna], type(df[colonna]), sep="\n") # df colonna e iterabile quindi posso estrarre i singoli valori della colona]
        print("Valori Colonna:")
        for valore in df[colonna]:
            print(valore, type(valore))

# funzione per analisi delle singole righe (osservazioni)
def scomposizione_dataframe_righe(df):
    print("Scomposizione in Righe")
    for index, obs in df.iterrows(): # metodo che permette di effettuare una struttura di raccolta indice e relativa appartenenza
        print(f"Riga {index}", obs, type(obs), sep="\n")
        print("Valori Riga:")
        for valore in obs:
            print(valore, type(valore))

# funzione per filtro dataframe su colonne
def filtro_dataframe_colonne(df):
    df_filtrato_colonne = df[["Reddito_annuo", "Soddisfazione"]]
    print(df_filtrato_colonne.to_string())

# funzione per filtro dataframe su valori osservazioni
def filtro_dataframe_osservazioni(df):
    valori = ["Laurea triennale", "Laurea magistrale"]
    df_filtrato_osservazioni = df[df["Titolo di studio"].isin(valori)]
    print(df_filtrato_osservazioni.to_string())

# funzione per controllo valori univoci variabili categoriali
def analisi_valori_univoci(df):
    df_categoriali = df.drop(["Età", "Reddito_annuo", "Spese_mensili"], axis=1) #to drop eliminare determinati elementi: axis 0 = drop sulle righe(osservazioni): 1= colonne
    for col in df_categoriali.columns:
        print(f"In colonna {col} abbiamo {df_categoriali[col].nunique()} valori univoci:") #nunique sarebbero i numeri dei valori (nan non viene conteggiato)
        for value in df_categoriali[col].unique(): #unique senza n davanti prende proprio i valori per esteso
            print(value)

# funzione per analisi indici statistici variabili quantitative
def analisi_indici_statistici(df):
    # indici generali variabili quantitative del df
    indici_generali = df.describe() #std viene calcolata sul campione e non sull`intera popolazione
    print("Indici statistici generali variabili quantitative:", indici_generali, sep="\n")
    # estrazione variabili quantitative
    df_quantitative = df.drop(["Soddisfazione", "Stato_civile", "Titolo di studio"], axis=1)
    # deviazione standard su popolazione
    for col in df_quantitative.columns:
        deviazione_standard_popolazione = df_quantitative[col].std(ddof=0) #
        print(f"Deviazione standard popolazione colonna {col}: {deviazione_standard_popolazione}")
    # moda variabili quantitative e categoriali
    for col in df.columns:
        print(f"Moda colonna {col}:", df[col].mode().iloc[0])
    # invocazione funzione per individuazione outliers
    print("----- INDIVIDUAZIONE OUTLIERS -----")
    for col in df_quantitative.columns:
        individuazione_outliers(df_quantitative, col)

# funzione per individuazione outliers nelle variabili quantitative; passo dataframe e colonna interessata
def individuazione_outliers(df, colonna):
    # calcolo differenza interquartile
    q1 = df[colonna].quantile(0.25)
    q3 = df[colonna].quantile(0.75)
    iqr = q3 - q1 #iqr = differenza interquartile
    # calcolo limiti inferiore/superiore outliers
    limite_inferiore = q1 - 1.5 * iqr
    limite_superiore = q3 + 1.5 * iqr
    # individuazione outliers
    outliers = df[(df[colonna] < limite_inferiore) | df[colonna] > limite_superiore] # in questo caso si usa | e non or: | è usato per operazioni vettoriali su Series booleane in Pandas, mentre or è usato per combinare singoli valori booleani; stiamo creando una series e non un dataframe
    print(f"Nella colonna {colonna} sono presenti n. {len(outliers)} ({(len(outliers) / len(df)) * 100}%)")
    if colonna == "Spese_mensili":
        generazione_diagramma_indici(df, colonna, limite_superiore, limite_inferiore)

# funzione per generare un diagramma a scatola degli indici delle variabili quantitative
def generazione_diagramma_indici(df, colonna, limite_superiore, limite_inferiore):
    # calcolo indici generali colonna
    indici_colonna = df[colonna].describe()
    # generazione grafico
    plt.boxplot(df[colonna]) # passiamo elemento con cui vogliamo creare il grafico

    # rappresentazione quartili
    plt.text(x=1.08, y=indici_colonna["75%"], s=f"Terzo Quartile {indici_colonna["75%"]}", color="b", fontsize=9) #s= quello che andiamo a scrivere; x= e il posizionamento sull``asse x (distanza dal centro del grafico)
    plt.text(x=1.08, y=indici_colonna["50%"], s=f"Mediana {indici_colonna["50%"]}", color="b", fontsize=9)
    plt.text(x=1.08, y=indici_colonna["25%"], s=f"Primo Quartile {indici_colonna["25%"]}", color="b", fontsize=9)


    # rappresentazione massimo e minimo
    plt.text(x=1.08, y=indici_colonna["max"], s=f"Massimo rilevato {indici_colonna["max"]}", color="g", fontsize=9)
    plt.text(x=1.08, y=indici_colonna["min"], s=f"Minimo rilevato {indici_colonna["min"]}", color="b", fontsize=9)

    # rappresentazione dei limiti outliers
    plt.axhline(y=limite_superiore, color="r", linestyle="--", linewidth=2)
    plt.text(x=1.08, y=limite_superiore + 300, s=f"Soglia Outlier Superiore {limite_superiore}", color="r", fontsize=10) #+ 300 ew per spostarlo senno viene appiccicato
    plt.axhline(y=limite_inferiore, color="r", linestyle="--", linewidth=2)
    plt.text(x=1.08, y=limite_inferiore - 650, s=f"Soglia Outlier Inferiore {limite_inferiore}", color="r", fontsize=10)

   # indicazioni testuali
    plt.title(f"Analisi indici colonna {colonna}")
    plt.ylabel(colonna)

    # render grafico
    plt.show()  # per mostrarlo



# generazione del dataframe da file csv
dataframe = pd.read_csv("../dataset/data_03.csv")

# invocazione funzioni
# analisi_generali(dataframe)
# scomposizione_dataframe_colonne(dataframe)
# scomposizione_dataframe_righe(dataframe)
# filtro_dataframe_colonne(dataframe)
# filtro_dataframe_osservazioni(dataframe)
# analisi_valori_univoci(dataframe)
analisi_indici_statistici(dataframe)