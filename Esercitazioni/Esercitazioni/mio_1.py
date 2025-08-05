anno_attuale = 2025
anno_nascita = int (input ("inserisci il tuo anno di nascita >>>"))
eta = anno_attuale - anno_nascita
eta_pari = eta % 2 == 0
print(f"l'età dell'utente è pari? {eta_pari}")



