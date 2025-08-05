parola = input(" inserisci una parola ").lower()
parola_booleana = parola == parola[::-1]

print(parola_booleana)