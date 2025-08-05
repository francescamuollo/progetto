# acquisizione input utente (genere)
genere = input("Digita F per femmina o M per maschio >>> ")

# output utente in base a valutazione input
if genere.upper() == "F": #caso Femmina
    print("Benvenuta")
elif genere.upper() == "M": #caso Maschio
    print("Benvenuto")
elif not genere: # stringa priva di ogni carattere è automaticamente false (not - contrario, quindi se è falsa diventa vera e esegue il print 'non hai digitato nulla')
    print("Non hai digitato nulla")
else:
    print("Hai digitato qualcosa che non capisco")

#La logica dell'elif è che se la prima condizione è falsa e solo se è falsa viene verificata la condizione dell'elif; se si fossero dovute controllare due condizioni insieme bisogna scrivere "if questo and questo"
