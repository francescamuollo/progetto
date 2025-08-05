nome = input("inserisci il tuo nome")
cognome = input("inserisci il tuo cognome")

print(nome)
print(cognome)

carattere_nome = len(nome)
carattere_cognome = len(cognome)
somma_caratteri = carattere_nome + carattere_cognome

print(f"la somma dei caratteri {nome} e {cognome} è {somma_caratteri}")