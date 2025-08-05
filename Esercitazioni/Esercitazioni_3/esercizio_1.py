

class Cerchio:

    def __init__(self, raggio):
        self.raggio = raggio
        self.pi = 3.14

    def circonferenza(self):
        return 2 * self.pi * self.raggio

    def area(self):
        return self.pi * (self.raggio ** 2)

scelta_raggio = float(input("Scrivi il raggio"))
mio_cerchio = Cerchio(scelta_raggio)
print("Area:",mio_cerchio.area())
print("Circonferenza:", mio_cerchio.circonferenza())


