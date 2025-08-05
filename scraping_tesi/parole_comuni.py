import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
from feel_it import SentimentClassifier
import nltk
import re
from collections import Counter

# Se non hai già scaricato stopwords
nltk.download("stopwords")
from nltk.corpus import stopwords
stopwords_ita = set(stopwords.words("italian"))

# === 1. Carica il file con le recensioni ===
df = pd.read_csv("recensioni_italia_2020_2021.csv")
df["recensione"] = df["recensione"].astype(str)

# === 2. Pulizia del testo ===
def pulisci_testo(testo):
    testo = testo.lower()
    testo = re.sub(r'\d+', '', testo)  # rimuove numeri
    testo = re.sub(r'[^\w\s]', '', testo)  # rimuove punteggiatura
    testo = re.sub(r'\s+', ' ', testo).strip()
    return testo

df["recensione_pulita"] = df["recensione"].apply(pulisci_testo)

# === 3. Analisi del sentiment con FEEL-IT ===
print("🔍 Calcolo sentiment...")

sentiment_model = SentimentClassifier()

def analizza_sentiment_feelit(testo):
    try:
        return sentiment_model.predict([testo])[0]  # 'positive' o 'negative'
    except:
        return "errore"

df["sentiment"] = df["recensione_pulita"].apply(analizza_sentiment_feelit)

# === 4. Parole più usate in recensioni positive e negative ===
def estrai_parole(testi):
    parole = []
    for frase in testi:
        for parola in frase.split():
            if parola not in stopwords_ita and len(parola) > 2:
                parole.append(parola)
    return parole

positive = df[df["sentiment"] == "positive"]["recensione_pulita"]
negative = df[df["sentiment"] == "negative"]["recensione_pulita"]

parole_positive = estrai_parole(positive)
parole_negative = estrai_parole(negative)

conteggio_positive = Counter(parole_positive).most_common(20)
conteggio_negative = Counter(parole_negative).most_common(20)

# === 5. Mostra parole più frequenti ===
print("\n🔵 Parole più frequenti nelle recensioni positive:")
for parola, freq in conteggio_positive:
    print(f"{parola}: {freq}")

print("\n🔴 Parole più frequenti nelle recensioni negative:")
for parola, freq in conteggio_negative:
    print(f"{parola}: {freq}")