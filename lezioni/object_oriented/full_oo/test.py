from object_oriented.full_oo.model.desktop import Desktop
from object_oriented.full_oo.model.laptop import Laptop
from object_oriented.principi.model.cordless import Cordless
from object_oriented.principi.model.smartphone import Smartphone

# dichiarazione e istanziazione oggetti concreti
desktop = Desktop("Windows", True) # se il monitor è incluso oppure no
laptop = Laptop("MAC-OS", False)
smartphone = Smartphone(12, "Nano-SIM")
cordless = Cordless(24, 7)
print(desktop)
print(laptop)
print(smartphone)
print(cordless)

# invocazioni possibili da superclassi base
desktop.installazione_software("PyCharm")
laptop.installazione_software("Eclipse")
desktop.sospensione_sistema()
laptop.sospensione_sistema()
smartphone.invio_chiamata("+39 27272")
cordless.invio_chiamata("+39 277373")
smartphone.connessione()
cordless.connessione()

# invocazioni possibili da superclasse Dispositivo
desktop.inizializzazione_dispositivo()
cordless.ricarica_batteria()
laptop.inizializzazione_dispositivo()
smartphone.ricarica_batteria()

# uguaglianza oggetti
smartphone_due = Smartphone(12, "Nano-SIM")
print(smartphone == smartphone_due) # false perchè l'operatore di uguaglianza quando lavora su oggetti complessi va a verificare la locazione di memoria; qualcuno nelle classi int/float/str ha effettuato un metodo che altera il comportamento dell'operatore di uguaglianza; per farlo venire uguale devo usare metodo dell'equal su smartphone (vai a vedere)
