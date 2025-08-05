a, b = 0, 1
sequenza = []

# Calcolo dei primi 20 numeri di Fibonacci
for _ in range(20):
    sequenza.append(a)
    a, b = b, a + b

# Stampa della sequenza su una riga
print(*sequenza)




















