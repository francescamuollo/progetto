import requests
from bs4 import BeautifulSoup
import time
import math
import pandas as pd

def estrai_recensioni_da_trustpilot(url_base, numero_desiderato=41099):
    recensioni_totali = []
    recensioni_per_pagina = 20
    pagine_necessarie = math.ceil(numero_desiderato / recensioni_per_pagina)

    for i in range(pagine_necessarie):
        url = f"{url_base}?page={i+1}"
        print(f"🔍 Scaricando: {url}")
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')

        # Cerca i testi delle recensioni
        recensioni = soup.find_all('p', {'data-service-review-text-typography': 'true'})

        for r in recensioni:
            if len(recensioni_totali) < numero_desiderato:
                recensioni_totali.append(r.text.strip())
            else:
                break

        if len(recensioni_totali) >= numero_desiderato:
            break

        time.sleep(2)  # rallenta per evitare blocchi

    print(f"\n✅ Totale recensioni raccolte: {len(recensioni_totali)}")
    return recensioni_totali

# 🔗 URL della pagina Trustpilot di Vinted
url_vinted = "https://fr.trustpilot.com/review/vinted.fr"

# 🔢 Quante recensioni vuoi estrarre?
recensioni = estrai_recensioni_da_trustpilot(url_vinted, numero_desiderato=41099)

# 👀 Mostra le prime 3
for i, r in enumerate(recensioni[:3], 1):
    print(f"\nRecensione {i}:\n{r}")

df = pd.DataFrame(recensioni, columns=["recensione"])
df.to_csv("recensioni_vinted_francia.csv", index=False, encoding='utf-8')
print("✅ File 'recensioni_vinted_francia.csv' salvato correttamente!")