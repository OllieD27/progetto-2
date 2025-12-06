
class Medico:
    def __init__(self,medico):
        self.medico = medico
        self.nome = medico["nome"]
        self.cognome = medico["cognome"]
        self.specializzazione = medico["specializzazione"]

    def visita_paziente(self,paziente):
        print(f"Dottor: {self.nome} {self.cognome} - Medico: {self.specializzazione} sta visitando {paziente}")

    def __str__(self):
        return f"{self.nome} - {self.cognome} - {self.specializzazione}"