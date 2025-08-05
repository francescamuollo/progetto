anno_attuale = 2025
anno_nascita = int (input("inserisci la tua data di nascita"))

eta = anno_attuale - anno_nascita
eta_pari = eta % 2 == 0

print(f"la tua età è {eta}")
print(f"la tua età è un numero pari? {eta_pari}")
