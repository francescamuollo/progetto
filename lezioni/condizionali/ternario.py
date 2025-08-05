# acquisizione età utente in input
eta = input("Digita la tua età >>> ")

# controllo dato in input
if eta.isnumeric(): #ritorna vero se la sequenza di caratteri della stringa sono numerici interi (0-9); tutto il resto ritorna false
    eta = int(eta) #input resistuisce stringhe quindi bisogna convertire in int
    print("Sei maggiorenne") if eta >= 18 else print("Sei minorenne") # solo Python
    messaggio = "Sei maggiorenne" if eta >= 18 else "Sei minorenne" # utilizzo generico
    print(messaggio)