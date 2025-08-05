import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
from tqdm import tqdm
import nltk
import re

# 1. Scarica le stopwords italiane (una volta sola)
nltk.download('stopwords')
from nltk.corpus import stopwords
stopwords_ita = stopwords.words('italian')

# 2. Funzione base di pulizia testo
def pulisci_testo(testo):
    testo = str(testo).lower()
    testo = re.sub(r"\d+", "", testo)  # rimuove numeri
    testo = re.sub(r"[^\w\s]", "", testo)  # rimuove punteggiatura
    testo = re.sub(r"\s+", " ", testo).strip()  # rimuove spazi doppi
    return testo

# 3. Carica recensioni
df = pd.read_csv("recensioni_vinted_italia.csv")
df["recensione"] = df["recensione"].astype(str).apply(pulisci_testo)
recensioni = df["recensione"].dropna().tolist()

# 4. TF-IDF
vectorizer = TfidfVectorizer(stop_words=stopwords_ita, max_df=0.9, min_df=2)
X = vectorizer.fit_transform(recensioni)

# 5. Elbow Method per trovare numero ottimale di cluster
distorsioni = []
K_range = range(2, 11)

print("\n🔍 Calcolo numero ottimale di temi...")

for k in tqdm(K_range):
    model = KMeans(n_clusters=k, random_state=42)
    model.fit(X)
    distorsioni.append(model.inertia_)

# 6. Mostra curva Elbow
plt.plot(K_range, distorsioni, marker='o')
plt.title("Metodo del Gomito - Scelta numero di temi")
plt.xlabel("Numero di cluster (temi)")
plt.ylabel("Distorsione (inertia)")
plt.grid(True)
plt.show()

# 7. Scegli numero cluster manualmente (dopo aver visto il grafico)
n_clusters = 4

# 8. Clustering finale
kmeans = KMeans(n_clusters=n_clusters, random_state=42)
kmeans.fit(X)
df["tema"] = kmeans.labels_

# 9. Parole chiave per ogni cluster
terms = vectorizer.get_feature_names_out()
print("\n📌 Temi trovati automaticamente:")
for i in range(n_clusters):
    centroid = kmeans.cluster_centers_[i]
    top_terms = centroid.argsort()[::-1][:10]
    print(f"\n🧠 Tema {i}:")
    for idx in top_terms:
        print(f" - {terms[idx]}")

# 10. Salva CSV
df.to_csv("recensioni_positive_con_tematiche_italia.csv", index=False)
print("\n✅ File salvato: recensioni_positive_con_tematiche_italia.csv")

# 11. Grafico finale
df["tema"].value_counts().sort_index().plot(kind="bar", title="Distribuzione recensioni per tema", color="skyblue")
plt.xlabel("Tema")
plt.ylabel("Numero recensioni")
plt.tight_layout()
plt.show()


# 🔍 Analisi sentiment accurata in italiano con FEEL-IT
from feel_it import SentimentClassifier

# Carica il modello
sentiment_model = SentimentClassifier()

# Funzione sentiment FEEL-IT
def analizza_sentiment_feelit(testo):
    try:
        return sentiment_model.predict([testo])[0]  # Restituisce 'positive' o 'negative'
    except:
        return "errore"

print("\n🔍 Calcolo sentiment con FEEL-IT...")
df["sentiment"] = df["recensione"].apply(analizza_sentiment_feelit)

# 📊 Grafico sentiment
import matplotlib.pyplot as plt

df["sentiment"].value_counts().plot.pie(
    autopct='%1.1f%%',
    colors=["green", "red", "gray"],
    startangle=90,
    title="Distribuzione del Sentiment (FEEL-IT)"
)
plt.ylabel("")
plt.tight_layout()
plt.show()

# ☁️ Nuvole di parole per ogni tema
from wordcloud import WordCloud

for tema in sorted(df["tema"].unique()):
    testo_tema = " ".join(df[df["tema"] == tema]["recensione"])
    wordcloud = WordCloud(width=800, height=400, background_color='white').generate(testo_tema)
    plt.figure(figsize=(8, 4))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis("off")
    plt.title(f"Nuvola di parole - Tema {tema}")
    plt.show()

# 📄 Report riassuntivo in PDF
from fpdf import FPDF

pdf = FPDF()
pdf.add_page()
pdf.set_font("Helvetica", size=14)
pdf.cell(0, 10, "Report Temi e Sentiment - Vinted", ln=True)

for tema in sorted(df["tema"].unique()):
    subset = df[df["tema"] == tema]
    conteggio = subset["sentiment"].value_counts()
    pdf.set_font("Helvetica", size=12)
    pdf.multi_cell(0, 10, f"Tema {tema} - {len(subset)} recensioni\n" +
                   "\n".join([f"{s}: {c}" for s, c in conteggio.items()]) + "\n")

pdf.output("report_riassuntivo_vinted_it.pdf")
print("\n📄 PDF generato: report_riassuntivo_vinted_it.pdf")