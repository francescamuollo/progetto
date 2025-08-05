import pandas as pd #convenzione, dopo libreria pandas si assegna un alias (pd) cosi si fa riferimento a quello piuttosto che pandas per intero

# dichiarazione di 2 liste con stesso n di elementi + dizionario di inclusione per le due liste
nomi = ["Maio", "Gianni", "Laura", "Sara"]
eta = [50, 32, 24, 18]
utenti = {"Nome":nomi, "Eta":eta} #chiave e valore associato (e un dizionario)

# generazione dataframe mediante dizionario
df_uno = pd.DataFrame(utenti) # costruttore di classe dataframe passando il dizionario utenti
print("Dataframe Uno:", df_uno, sep="\n") # per ogni osservazione pd crea un indicizzazione (0,1,2 ecc) associata ai valori

# generazione dataframe mediante liste (con iterazione)
df_due = pd.DataFrame([[nomi[i], eta[i]] for i in range(len(nomi))], columns=["Nome", "Eta"]) # i = indice di iterazione
print("Dataframe Due:", df_due, sep="\n")

# generazione dataframe mediante liste (con trasposizione)
df_tre = pd.DataFrame([nomi, eta]).T # abbreviazione metodo transpose
df_tre.columns = ["Nome", "Eta"]
print("Dataframe Tre:", df_tre, sep="\n")

# generazione dataframe mediante file csv (con intestazione originale)
df_quattro = pd.read_csv("../dataset/data_01.csv")
print("Dataframe Quattro:", df_quattro, sep="\n")

# generazione dataframe mediante file csv (con intestazione modificata)
df_cinque = pd.read_csv("../dataset/data_01.csv", skiprows=1, names=["i", "n", "c", "u", "p"]) #skiiprows 1 dice a python di ignorare la riga zero (quella con le intestazioni complete)
print("Dataframe Cinque:", df_cinque, sep="\n")

# generazione dataframe mediante file json con intestazione originale
df_sei = pd.read_json("../dataset/data_02.json")
print("Dataframe Sei:", df_sei, sep="\n")

# generazione dataframe mediante file json (con intestazione modificata)
df_sette = pd.read_json("../dataset/data_02.json")
df_sette.columns = ["i", "n", "c", "u", "p"]
df_sette.rename(columns={"p":"pwd"}, inplace=True) #sto facendo la modifica sull'oggetto a cui puntava la variabile df sette: quindi inplace=True viene utilizzato per modificare un oggetto DataFrame direttamente, senza creare una copia. In altre parole, l'operazione viene eseguita "sul posto", cambiando l'oggetto originale
print("Dataframe Sette:", df_sette, sep="\n")