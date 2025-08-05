import requests
from bs4 import BeautifulSoup
import time
import pandas as pd

def estrai_4_recensioni_con_data(url_base):
    tutte_recensioni = []
    pagina = 1
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                      "(KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36"
    }

    while len(tutte_recensioni) < 4:
        url = f"{url_base}?page={pagina}"
        print(f"📄 Scarico pagina {pagina}: {url}")
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')

        blocchi = soup.find_all('section', {'data-service-review-card-paper': 'true'})
        if not blocchi:
            print("🚫 Nessuna nuova recensione trovata. Fine scraping.")
            break

        for blocco in blocchi:
            if len(tutte_recensioni) >= 4:
                break

            testo_tag = blocco.find('p', {'data-service-review-text-typography': 'true'})
            testo = testo_tag.text.strip() if testo_tag else ""

            data_tag = blocco.find('time')
            data = data_tag['datetime'][:10] if data_tag and data_tag.has_attr('datetime') else ""

            if testo:
                tutte_recensioni.append({"recensione": testo, "data": data})

        pagina += 1
        time.sleep(2)

    print(f"\n📊 Totale recensioni raccolte: {len(tutte_recensioni)}")
    return tutte_recensioni

# ✅ URL Trustpilot Vinted Italia
url = "https://it.trustpilot.com/review/vinted.it"
recensioni = estrai_4_recensioni_con_data(url)

# Salva in CSV
df = pd.DataFrame(recensioni)
df.to_csv("prime_4_recensioni_vinted.csv", index=False, encoding='utf-8')
print("\n💾 File salvato: prime_4_recensioni_vinted.csv")