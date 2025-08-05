"""
CALCOLARE IL PIANO DI AMMORTAMENTO DI UN FINANZIAMENTO
(metodo di calcolo italiano -> quota capitale costante e rata variabile)
input utente (da recuperare):
- Importo del finanziamento
- Durata del finanziamento (in anni)
- Numero delle rate annuali (ad esempio 12 rate/anno)
- Tasso di interesse (ad esempio 5%)

Verifica input utente
Conversione input utente in numerici
Calcolo effettivo piano ammortamento
Stampa di una tabella del piano di ammortamento (Rata n.  Totale Rata  Quota Interessi  Quota Capitale  Residuo Da Pagare)
"""

# funzione per l'acquisizione input utente
def acquisizione_input():
    importo_finanziamento = input("Inserisci importo del finanziamento >>> ").strip() #toglie eventuali spazi vuoti a inizio e fine
    durata_finanziamento = input("Inserisci la durata in anni >>> ").strip()
    rate_annuali = input("Inserisci il numero delle rate di rimborso annuali >>> ").strip()
    tasso_interesse = input("Inserisci il tasso di interesse(ad esempio 5 per 5% >>> ").strip() .replace("%", "")
    #queste sono variabili locali, valgono nella funzione e basta; però ho bisogno di questi dati
    return importo_finanziamento, durata_finanziamento, rate_annuali, tasso_interesse #ritorna una tupla

"""
ESTENSIONE DELLA LIST COMPREHENSION
convertiti = []
for valore in valori:
    convertiti.append(int(valore))
"""

# funzione per controllo e conversione sicura degli input
def conversione_input(valori): #riceve una tupla
    if all(valore.isnumeric() for valore in valori): #sto dicendo: itera in valori e vai a verificare se valore è composto solo da caratteri numerici e fai l'operazione per tutti gli elementi della tupla; se ritorni true per tutti la condizione viene effettivamente rispettata
        convertiti = [int(valore) for valore in valori]
        return convertiti
    else:
        return None

# funzione per calcolare il piano di ammortamento (lista bidimensionale)
def calcolo_ammortamento(valori):
    # unpackaging della lista valori ricevuta
    importo, anni, rate_anno, tasso = valori
    # dati preliminari necessari per il calcolo
    totale_rate = anni * rate_anno
    tasso_effettivo = tasso / 100
    quota_capitale_rata = importo / totale_rate
    # definizione tabella piano ammortamento e riga di intestazione
    piano_ammortamento = [
        ["N° Rata", "Totale Rata", "Quota Interessi", "Quota Capitale", "Capitale Residuo"]
    ] # La prima riga della tabella è l'intestazione, che descrive le colonne.
    # popolamento tabella
    for indice in range(1, totale_rate + 1): #Aggiungendo + 1 a totale_rate, ci assicuriamo che il ciclo includa anche la rata totale_rate
        interessi_rata = ((importo * tasso_effettivo) * anni) / totale_rate
        totale_rata = quota_capitale_rata + interessi_rata
        capitale_residuo = importo - quota_capitale_rata
        riga_rata = [
            f"Rata n. {indice}", # intestazione riga
            f"{totale_rata:.2f}", #:.2f: formattare un numero decimale in modo da visualizzare esattamente due cifre dopo la virgola
            f"{interessi_rata:.2f}",
            f"{quota_capitale_rata:.2f}",
            f"{capitale_residuo:.2f}"
        ]
        piano_ammortamento.append(riga_rata)
        importo = capitale_residuo
    return piano_ammortamento

# funzione per stampare il piano di ammortamento in formato tabellare
def stampa_ammortamento(piano_ammortamento):
    for riga in piano_ammortamento:
        for cella in riga:
            print("{:^20}".format(cella), end=" ") #struttura tabellare con 20 caratteri; + ^ centro colonna
        print() #ci fa andare a capo

# funzione di avvio programma
def start():
    valori_acquisiti = conversione_input(acquisizione_input())
    if valori_acquisiti:
        piano_ammortamento = calcolo_ammortamento(valori_acquisiti)
        # print(piano_ammortamento)
        # pass
        stampa_ammortamento(piano_ammortamento)
    else:
        print("Hai sbagliato ad inserire qualche dato. Riavvia e riprova")

# invocazione funzione di avvio
start()
