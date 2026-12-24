from abc import ABC, abstractmethod


class Entite(ABC):
    def __init__(self, nom: str, position: int, energie: int) -> None:
        self._nom = nom
        self._position = position
        self._energie = max(0, energie)

    @property
    def nom(self) -> str:
        return self._nom

    @property
    def position(self) -> int:
        return self._position

    @property
    def energie(self) -> int:
        return self._energie

    @property
    def a_de_l_energie(self) -> bool:
        return self._energie > 0

    @abstractmethod
    def agir(self) -> None:
        pass

    def draw(self) -> str:
        return f"{self._nom} @ pos={self._position}, energie={self._energie}"

    def __str__(self) -> str:
        return self.draw()


class Personnage(Entite, ABC):
    def _consommer_energie(self, cout: int) -> bool:
        if cout < 0:
            return False
        if self._energie < cout:
            return False
        self._energie -= cout
        return True

    def _gagner_energie(self, gain: int) -> None:
        if gain > 0:
            self._energie += gain


class PereNoel(Personnage):
    def __init__(self, nom: str, position: int = 0, energie: int = 30, cout_pas: int = 5) -> None:
        super().__init__(nom, position, energie)
        self._cout_pas = max(1, cout_pas)
        self._cadeaux_livres = 0

    @property
    def cadeaux_livres(self) -> int:
        return self._cadeaux_livres

    def avancer(self, pas: int = 1) -> bool:
        if pas <= 0:
            return False
        cout = pas * self._cout_pas
        if not self._consommer_energie(cout):
            print(f"{self._nom} n'a plus assez d'énergie pour avancer.")
            return False
        self._position += pas
        return True

    def manger(self, cookie: "Cookie") -> bool:
        if not isinstance(cookie, Cookie):
            return False
        gain = cookie.consommer()
        if gain <= 0:
            print(f"Plus de {cookie.nom} disponible.")
            return False
        self._gagner_energie(gain)
        print(f"{self._nom} mange un {cookie.nom} (+{gain} énergie).")
        return True

    def livrer(self, enfant: "Enfant", cheminee: "Cheminee") -> bool:
        if not isinstance(enfant, Enfant) or not isinstance(cheminee, Cheminee):
            return False

        if cheminee.est_allumee:
            print(f"Entrée impossible dans {cheminee.nom} : le feu est allumé !")
            return False

        if not enfant.est_sage:
            print(f"{enfant.nom} n'a pas été assez sage cette année.")
            return False

        if enfant.a_recu:
            return True

        if not self._consommer_energie(3):
            print(f"{self._nom} est trop fatigué pour descendre la cheminée.")
            return False

        enfant.recevoir_cadeau()
        self._cadeaux_livres += 1
        print(enfant.reagir())
        return True

    def agir(self) -> None:
        self.avancer(1)


class Enfant(Personnage):
    def __init__(
        self,
        nom: str,
        position: int,
        energie: int = 10,
        est_sage: bool = True,
        a_recu: bool = False,
    ) -> None:
        super().__init__(nom, position, energie)
        self._est_sage = est_sage
        self._a_recu = a_recu

    @property
    def est_sage(self) -> bool:
        return self._est_sage

    @property
    def a_recu(self) -> bool:
        return self._a_recu

    def recevoir_cadeau(self) -> None:
        self._a_recu = True

    def reagir(self) -> str:
        if self._a_recu:
            return f"Joyeux Noël, {self._nom}, tu as eu ton cadeau !"
        return f"{self._nom} attend encore le Père Noël."

    def agir(self) -> None:
        pass

    def draw(self) -> str:
        statut = "sage" if self._est_sage else "pas sage"
        cadeau = "cadeau reçu" if self._a_recu else "sans cadeau"
        return f"{super().draw()} | {statut}, {cadeau}"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Enfant):
            return NotImplemented
        return self._nom == other._nom and self._est_sage == other._est_sage


class Ressource(Entite, ABC):
    pass


class Cheminee(Ressource):
    def __init__(self, nom: str, position: int, est_allumee: bool = True, energie: int = 0) -> None:
        super().__init__(nom, position, energie)
        self._est_allumee = est_allumee

    @property
    def est_allumee(self) -> bool:
        return self._est_allumee

    def eteindre(self) -> None:
        self._est_allumee = False

    def allumer(self) -> None:
        self._est_allumee = True

    def agir(self) -> None:
        pass

    def draw(self) -> str:
        etat = "ALLUMÉE" if self._est_allumee else "ÉTEINTE"
        return f"{self._nom} @ pos={self._position} [{etat}]"


class Cookie(Ressource):
    def __init__(self, nom: str, position: int, energie_rendue: int, quantite: int) -> None:
        super().__init__(nom, position, energie_rendue)
        self._quantite = max(0, quantite)

    @property
    def quantite(self) -> int:
        return self._quantite

    def consommer(self) -> int:
        if self._quantite <= 0:
            return 0
        self._quantite -= 1
        return self._energie

    def agir(self) -> None:
        pass

    def draw(self) -> str:
        return f"{self._nom} @ pos={self._position} | stock={self._quantite}, +{self._energie} énergie"


class Maison:
    def __init__(
        self,
        nom: str,
        position: int,
        est_allumee: bool = True,
        cookies: Cookie | None = None,
        enfants: list[Enfant] | None = None,
    ) -> None:
        self._nom = nom
        # Composition : la cheminée appartient au cycle de vie de la maison
        self._cheminee = Cheminee(f"Cheminée de {nom}", position, est_allumee=est_allumee)
        self._cookies = cookies if isinstance(cookies, Cookie) else Cookie("Cookie", position, 15, 0)
        # Agrégation : les enfants existent indépendamment de la maison
        self._enfants: list[Enfant] = []
        if enfants:
            for enfant in enfants:
                self.ajouter_enfant(enfant)

    @property
    def cheminee(self) -> Cheminee:
        return self._cheminee

    def ajouter_enfant(self, enfant: Enfant) -> None:
        if not isinstance(enfant, Enfant):
            print("Objet invalide : ce n'est pas un Enfant.")
            return
        self._enfants.append(enfant)

    def tour_de_jeu(self, pere_noel: PereNoel) -> bool:
        if pere_noel.position < self._cheminee.position:
            if not pere_noel.avancer(1):
                if pere_noel.energie < 5 and self._cookies.quantite > 0:
                    pere_noel.manger(self._cookies)
                return False

        if pere_noel.position >= self._cheminee.position:
            for enfant in self._enfants:
                if enfant.est_sage and not enfant.a_recu:
                    if self._cheminee.est_allumee and pere_noel.energie >= 5:
                        print(f"Le Père Noël attend que {self._cheminee.nom} s'éteigne.")
                        return False
                    pere_noel.livrer(enfant, self._cheminee)

        enfants_sages = [e for e in self._enfants if e.est_sage]
        return all(e.a_recu for e in enfants_sages)

    def bilan(self) -> str:
        livres = sum(1 for e in self._enfants if e.a_recu)
        sages = sum(1 for e in self._enfants if e.est_sage)
        return f"Maison '{self._nom}' : {livres}/{sages} enfant(s) sage(s) livré(s)."


if __name__ == "__main__":
    enfant_sage = Enfant("Léo", position=5, est_sage=True)
    enfant_pas_sage = Enfant("Maya", position=5, est_sage=False)
    enfant_sage2 = Enfant("Loic", position=5, est_sage=True)
    # Test __eq__ (chapitre 13-11)
    assert enfant_sage == Enfant("Léo", position=99, est_sage=True)
    assert enfant_sage != enfant_pas_sage
    assert enfant_sage != enfant_sage2

    cookies = Cookie("Cookie au chocolat", position=5, energie_rendue=20, quantite=2)
    maison = Maison("Villa Sapin", position=5, est_allumee=True, cookies=cookies, enfants=[enfant_sage,enfant_sage2, enfant_pas_sage])
    pere_noel = PereNoel("Père Noël", position=0, energie=18, cout_pas=4)

    for tour in range(1, 12):
        if tour == 4:
            pere_noel.manger(cookies)
        if tour == 6:
            maison.cheminee.eteindre()
            print("Le feu de la cheminée est éteint.")

        termine = maison.tour_de_jeu(pere_noel)
        print(f"Tour {tour} -> {pere_noel} | {maison.cheminee}")
        if termine:
            break

    print("\n--- Bilan final ---")
    print(maison.bilan())
    for enfant in (enfant_sage,enfant_sage2, enfant_pas_sage):
        print(" ", enfant)
    print(" ", cookies)