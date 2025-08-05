import random
import string
class Contatto:

    contatti = []

    def __init__(self, nome, cognome, eta):
        self.nome = nome
        self.cognome = cognome
        self.eta = eta
        self.password = self.nome[-3:] + self.cognome[:3]
        if len(self.password) <6:
            lettere = string.ascii_letters
            self.password = "".join(random.choice(lettere) for _ in range(6))

    def __repr__(self):
        return f"Nome:{self.nome}\nCognome:{self.cognome}\nEtà:{self.eta}\nPassword:{self.password}"

while True:
    primo_nome = input("Inserisci tuo nome >>> ")
    if primo_nome.isnumeric():
        print("Hai inserito caratteri sbagliati")
        continue

    primo_cognome = input("Inserisci il tuo cognome >>> ")
    if primo_cognome.isnumeric():
        print("Hai inserito dei caratteri non idonei")
        primo_cognome = input("Inserisci il tuo cognome >>> ")

    prima_eta = input("Inserisci età >>> ")
    if not prima_eta.isnumeric():
        print("Devi inserire un numero")
        prima_eta = input("Inserisci età >>> ")

    utente_uno = Contatto(primo_nome, primo_cognome, prima_eta)
    print(utente_uno)

    break

#     def genera_password(self):
#         try:
#             if len (self.nome) >= 3 and len(self.cognome) >= 3:
#                 return self.nome[-3:] + self.cognome[:3]
#             else:
#                 return ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(6))
#         except Exception as e:
#             return "La password non è valida"
#
#
#     def __repr__(self):
#         return f"CONTATTO\nNome: {self.nome}\nCognome: {self.cognome}\nEtà: {self.eta}\nPassword: {self.password}--------------------"
#
# for _ in range(2):
#     n = input("Inserire nome contatto")
#     c = input("Inserire cognome contatto")
#     e = input("Inserisci età contatto")
#     p = print(genera_password)
#     Contatto(n,c,e,p)
#
# #lettura dati registrati
# for contatto in Contatto.contatti:
#     print(contatto)

