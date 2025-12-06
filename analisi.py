

class Analisi:

    def valuta(self,analisi,valori,criteri):
        for i in range(len(analisi)):
            a = analisi[i]
            v = valori[i]
            c = criteri[i]

            if v > c:
                print(f"Esame {a} con valore {v} e piu alto rispetto la norma {c}")
            else:
                print(f"Esame {a} con valore {v} rispetta i parametri {c}")
