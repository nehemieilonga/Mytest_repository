class Livres:
    def __init__(self, titre: str, est_disponible: bool = True) -> None:
        self._titre = titre
        self._est_disponible = est_disponible

    @property
    def titre(self) -> str:
        return self._titre

    @property
    def est_disponible(self) -> bool:
        return self._est_disponible

    def emprunter(self) -> bool:
        if self._est_disponible:
            self._est_disponible = False
            return True
        return False

    def deposer(self) -> None:
        if not self._est_disponible:
            self._est_disponible = True

    def __str__(self) -> str:
        etat = "DISPO" if self._est_disponible else "EMPRUNTÉ"
        return f"[{etat}] {self._titre}"


class Bibliotheque:
    def __init__(self, nom: str, livres: list[Livres] | None = None) -> None:
        self._nom = nom
        self._livre: list[Livres] = []
        if livres:
            for livre in livres:
                self.ajouter(livre)

    def ajouter(self, livre: Livres) -> None:
        if not isinstance(livre, Livres):
            print("Objet invalide : ce n'est pas un livre.")
            return
        self._livre.append(livre)

    def emprunter(self, titre: str) -> bool:
        for livre in self._livre:
            if livre.titre == titre:
                if livre.emprunter():
                    return True
                print("Livre impossible à emprunter car non disponible")
                return False
        print("Livre introuvable dans la bibliothèque")
        return False

    def deposer(self, titre: str) -> None:
        for livre in self._livre:
            if livre.titre == titre:
                if livre.est_disponible:
                    print("Livre déjà remis")
                else:
                    livre.deposer()
                return
        print("Livre introuvable dans la bibliothèque")

    def __str__(self) -> str:
        dispos = sum(1 for livre in self._livre if livre.est_disponible)
        return f"Bibliothèque '{self._nom}' : {dispos}/{len(self._livre)} disponible(s)"


if __name__ == "__main__":
    livre1 = Livres("The Chess Master", True) #exemple de livres
    livre2 = Livres("Avengers: Doomsday", False)
    livre3 = Livres("The five next moves", True)
    livre4 = Livres("Ego is the enemy", True)
    biblio = Bibliotheque("Principale", [livre1, livre2, livre3, livre4])
    print(biblio)

    biblio.deposer("Avengers: Doomsday")
    biblio.emprunter("The Chess Master")
    biblio.emprunter("The Chess Master")  # déjà emprunté
    biblio.deposer("The Chess Master")
    biblio.deposer("Ego is the enemy")

    print(biblio)
    for livre in (livre1, livre2, livre3, livre4):
        print(" ", livre)