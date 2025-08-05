import joblib
import pandas as pd

# dichiarazione di un nuovo fiore
nuovo_fiore = {
    "sepal_length": 5.8,
    "sepal_width": 2.7,
    "petal_length": 4.1,
    "petal_width": 1.0
}

# conversione del dizionario in dataframe
df_nuovo_fiore = pd.DataFrame([nuovo_fiore]) # servono quadre perchè è una singola osservazione, altrimenti creerebbe una series; questa è la modalità più semplice che offre pandas per creare un dataframe da un dizionario

# recupero modello predittivo e scaler dai file
modello_predittivo = joblib.load("modello_iris.joblib")
scaler_modello = joblib.load("scaler_iris.joblib")

# standardizzazione dei nuovi dati e predizione
df_nuovo_fiore_std = scaler_modello.transform(df_nuovo_fiore) # transform come abbiamo fatto nei dati di test
print(f"Classe Predetta: {modello_predittivo.predict(df_nuovo_fiore_std)[0]}") # tiriamo fuori dall'array il primo elemento (0) ovvero il nome della classe predetta
# dice secondo i dati che il fiore che corrisponde ai dati è l'iris versicolor