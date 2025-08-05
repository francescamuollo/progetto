# codice del linguaggio predefinito nel dispositivo
linguaggio = "it"

# analisi valore acquisito per impostazione GUI (Graphic User Interface)
match linguaggio:
    case "fr":
        print("Impostiamo interfaccia in francese")
    case "it" | "IT": #| significa or
        print("Impostiamo interfaccia in italiano")
    case "de":
        print("Impostiamo interfaccia in tedesco")
    case _: #case_ riguarda tutti i casi che non rientrano nei precedenti, è un'impostazione predefinita
        print("Impostiamo interfaccia in inglese")