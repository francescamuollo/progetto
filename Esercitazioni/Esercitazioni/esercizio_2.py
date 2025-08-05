anno_attuale = 2025
anno_nascita = int (input("inserisci la tua data di nascita"))

eta = anno_attuale - anno_nascita
maggiorenne = eta >= 18

print(f"l'età dell'utente è {eta}")
print(f"l'utente è maggiorenne? {maggiorenne}")

