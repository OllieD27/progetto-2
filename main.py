import numpy as np
from paziente import Paziente
from medico import Medico
from analisi import Analisi

# Tre pazienti diversi con i dati dentro un dizionario
paziente_1 = {
    "nome":"Mario",
    "cognome":"Rossi",
    "eta":45,
    "peso":78.5,
    "codice_fiscale":"RSSMRA80A01A271M",
    "analisi":["colesterolo totale","colesterolo LDL","colesterolo HDL"],
    "valori": [250,100,70],
    "criteri":[200,100,50]
}

paziente_2 = {
    "nome":"Anna",
    "cognome":"Rossi",
    "eta":25,
    "peso":50.5,
    "codice_fiscale":"RSSNNA80A01A271Z",
    "analisi":["colesterolo totale","colesterolo LDL","colesterolo HDL"],
    "valori": [210,90,65],
    "criteri":[200,100,50]
}

paziente_3 = {
    "nome":"Lucca",
    "cognome":"Rossi",
    "eta":35,
    "peso":73.5,
    "codice_fiscale":"RSSLCC80A01A271K",
    "analisi":["colesterolo totale","colesterolo LDL","colesterolo HDL"],
    "valori": [260,150,80],
    "criteri":[200,100,50]
}

# Tre medici con i dati detro un dizionario
medico_1 = {
    "nome":"Matteo",
    "cognome":"Ferrari",
    "specializzazione":"Chirurgo"
}
medico_2 = {
    "nome":"Antonio",
    "cognome":"Sordi",
    "specializzazione":"Gastroenterologo"
}

medico_3 = {
    "nome":"Stefano",
    "cognome":"Amadeo",
    "specializzazione":"Ortopedico"
}
analisi = Analisi()
# Istanza 1
mario = Paziente(paziente_1)
dr_matteo = Medico(medico_1)
dr_matteo.visita_paziente(mario.scheda_personale)
analisi.valuta(mario.analisi,mario.valori,mario.criteri)
print(mario.statistiche_analisi)

print("\n")

# Istanza 2
anna = Paziente(paziente_2)
dr_antonio = Medico(medico_2)
dr_antonio.visita_paziente(anna)
analisi.valuta(anna.analisi,anna.valori,anna.criteri)
print(anna.statistiche_analisi)

print("\n")

# Istanza 3
lucca = Paziente(paziente_3)
dr_stefano = Medico(medico_3)
dr_stefano.visita_paziente(lucca)
analisi.valuta(lucca.analisi,lucca.valori,lucca.criteri)
print(lucca.statistiche_analisi)