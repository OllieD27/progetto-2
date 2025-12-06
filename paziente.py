import numpy as np

class Paziente:
    def __init__(self,paziente):
        self.paziente = paziente
        self.nome = self.paziente["nome"]
        self.cognome = self.paziente["cognome"]
        self.eta = self.paziente["eta"]
        self.peso = self.paziente["peso"]
        self.codice_fiscale = self.paziente["codice_fiscale"]
        self.analisi = self.paziente["analisi"]
        self.valori = self.paziente["valori"]
        self.criteri = self.paziente["criteri"]

    @property
    def scheda_personale(self):
        return f"Nome: {self.nome} | Cognome: {self.cognome} | Eta: {self.eta} | C.F: {self.codice_fiscale}"

    def __str__(self):
        return f"{self.nome} - {self.cognome} - {self.codice_fiscale} - {self.eta}"

    @property
    def risultato_analisi(self):
        arr = np.array([self.valori])
        return arr

    @property
    def statistiche_analisi(self):
        min_value = self.risultato_analisi.min()
        max_value = self.risultato_analisi.max()

        media = self.risultato_analisi.mean()
        std = self.risultato_analisi.std()
        deviazione_standard = (self.risultato_analisi - media) / std

        return (f"Valore minimo: {min_value} - Valore massimo {max_value}\n"
                f"Media dei valori: {round(media,2)} \n"
                f"Deviazione standard dei valori {deviazione_standard}")