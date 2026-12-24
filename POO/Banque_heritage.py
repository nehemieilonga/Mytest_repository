class CompteBancaire:
    def __init__(self, titulaire: str, solde: float = 0.0) -> None:
        self._titulaire = titulaire
        self._solde = max(0.0, solde)

    @property
    def titulaire(self) -> str:
        return self._titulaire

    @property
    def solde(self) -> float:
        return self._solde

    def deposer(self, montant: float) -> None:
        if montant > 0:
            self._solde += montant

    def retirer(self, montant: float) -> bool:
        if 0 < montant <= self._solde:
            self._solde -= montant
            return True
        return False

    def __str__(self) -> str:
        return f"Mr/Mme {self._titulaire} a un solde de {self._solde:.2f}"


class CompteEpargne(CompteBancaire):
    def __init__(self, titulaire: str, solde: float = 0.0, taux_interet: float = 0.02) -> None:
        super().__init__(titulaire, solde)
        self._taux_interet = max(0.0, taux_interet)

    @property
    def taux_interet(self) -> float:
        return self._taux_interet

    def appliquer_interets(self) -> None:
        self._solde += self._solde * self._taux_interet

    def __str__(self) -> str:
        return f"{super().__str__()} en epargne (taux : {self._taux_interet * 100:.2f}%)"


if __name__ == "__main__":
    compte_b1 = CompteBancaire("Henry Desailles", 10000.00)
    compte_b2 = CompteBancaire("Marie Devillez", 5000.00)
    compte_b3 = CompteBancaire("Loic Leberger", 500.00)

    compte_e1 = CompteEpargne("Henry Desailles", 6000.00, 0.02)
    compte_e2 = CompteEpargne("Marie Devillez", 1000.00, 0.02)
    compte_e3 = CompteEpargne("Loic Leberger", 500.00, 0.02)

    compte_b1.retirer(2000.0)
    compte_e1.appliquer_interets()
    compte_e3.deposer(200)
    print(compte_b1)
    print(compte_e1) 
    print(compte_b3)
    print(compte_e3)
