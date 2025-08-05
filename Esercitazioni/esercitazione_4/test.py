from esercitazione_4.model.autovettura import Autovettura
from esercitazione_4.model.cliente import Cliente
from esercitazione_4.model.furgone import Furgone
from esercitazione_4.model.noleggio import Noleggio
from esercitazione_4.model.veicolo import Veicolo


def input_veicolo():
    while True:
        scelta_veicolo = input("Scegli autovettura = A / furgone = F").upper()
        if scelta_veicolo == "A" or scelta_veicolo == "F":
            break
        else:
            print("Scelta non valida")

    marca = input("Inserisci marca:")
    if marca:
        modello = input("Inserisci modello:")
        if modello:
            targa = input("Inserisci targa:")
            if len(targa) == 7:
                tariffa = float(input("Inserisci la tariffa in Euro"))
                if tariffa > 0:
                    match scelta_veicolo:
                        case "A":
                            numero_porte = int(input("Inserisci numero porte"))
                            tipo_cambio = input("Inserisci cambio manuale/automatico")
                            Autovettura(marca, modello, targa, tariffa, numero_porte, tipo_cambio)
                        case "F":
                            portata = int(input("Inserisci portata"))
                            dimensioni = tuple(input("Inserisci dimensioni (lunghezza,larghezza,altezza)".split(",")))
                            Furgone(marca, modello, targa, tariffa, portata, dimensioni)
                else:
                    print("Tariffa non valida")
                    exit(1)

            else:
                print("Targa non valida")
                exit(1)
        else:
            print("Modello non valido")
            exit(1)

    else:
        print("Marca non valida")
        exit(1)





def input_cliente():
    nome = input("Scrivi il tuo nome:")
    cognome = input("Scrivi il tuo cognome")
    numero_patente = input("Scrivi il numero della tua patente")
    return Cliente(nome, cognome, numero_patente)

def input_noleggio():
    cliente = input_cliente()
    veicolo = input_veicolo()
    data_inizio = input("Inserisci data inizio in formato gg-mm-aaaa")
    data_fine = input("Inserisci data fine in formato gg-mm-aaaa")
    return Noleggio(data_inizio, data_fine, veicolo, cliente)

noleggio_uno = input_noleggio()

