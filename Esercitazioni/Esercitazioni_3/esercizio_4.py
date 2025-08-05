class Prodotti:

    catalogo = []

    def __init__(self, nome=None, prezzo=None):
        self.nome = nome
        self.prezzo = prezzo
    def __repr__(self):
        return f"Nome prodotto:{self.nome} - prezzo {self.prezzo}Euro"

    @classmethod
    def popolamento_catalogo(cls, *args):
        for prodotti in args:
            cls.catalogo.append(prodotti)



# prodotto_uno = Prodotti("Maglia", "10")
# prodotto_due = Prodotti("Jeans", "30")
#
# print(prodotto_uno)
# print(prodotto_due)
# #aggiunta prodotti al catalogo
# Prodotti.popolamento_catalogo(prodotto_uno, prodotto_due)
# print(Prodotti.catalogo)

while True:
    prodotto_uno = input("Inserisci il nome del prodotto, cat per visionare il catalogo o end per uscire >>> ").lower()
    if prodotto_uno.isnumeric():
        print("Hai inserito un prodotto non valido.")
        continue
    elif prodotto_uno == "cat":
        print(Prodotti.catalogo)
        continue
    elif prodotto_uno == "end":
        print("Arrivederci")
        break
    prezzo_prodotto = input("Inserisci il prezzo del prodotto >>> ")
    if not prezzo_prodotto.isnumeric():
        prezzo_prodotto = input("Prezzo non valido. Inserisci un Prezzo valido >>> ")
    mio_prodotto = Prodotti(prodotto_uno, prezzo_prodotto)
    Prodotti.popolamento_catalogo(mio_prodotto)
    print(Prodotti.catalogo)


