from time import sleep

for ore in range(24):
    for minuti in range(60):
        for secondi in range(60):
            print(f"{ore}:{minuti}:{secondi}")
            sleep(1)
#altro metodo:
ore = 0
minuti = 0
secondi = 0
while ore < 24:
    print(f"{ore:02}:{minuti:02}:{secondi:02}")
    secondi +=1
    if secondi == 60:
        secondi = 0
        minuti += 1
    if minuti == 60:
        minuti = 0
        ore +=1

