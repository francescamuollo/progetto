class Cerchio:

    def __init__(self, raggio):
        self.raggio = raggio
        self.pigreco = 3.14

# metodi di istanza
    def circonferenza (self):
        return 2 * self.pigreco * self.raggio

    def area (self):
        return self.pigreco * (self.raggio **2)


Raggio = input("Scrivi il raggio del cerchio")
mio_cerchio = Cerchio(Raggio)
# Richiamo istanze
print("Circonferenza", mio_cerchio.circonferenza)
print("Area", mio_cerchio.area)





