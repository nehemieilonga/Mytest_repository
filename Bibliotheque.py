class Livres:
    def __init__(self, titre, est_disponible=True):
        self._titre= titre
        self._est_disponible=est_disponible

    @property
    def titre(self):
        return self._titre

    def est_disponible(self):
        return self._est_disponible
    
class Bibliotheque:
    def __init__(self, nom, livre: list[Livres]):
        self._nom = nom
        self._livre : list[Livres]=[]
        if livre :
            for livres in livre:
                self._ajouter(livres)

    def ajouter(self,livre : list[Livres]):
        if not self._isinstance:
            print ("Il y'a qu'un seul exemplaire de livre")
        else:
            self._livre.append(livre)

    def emprunter(self):
        if self._estdisponible:
            self._estdisponible=False
        else:
            print ("Livre impossible a emprunté car non disponible")
    def deposer(self):
        if not self._estdisponible:
            self._estdisponible=True
        else: 
           print("Livre deja remis") 

    def __str__(self):
        return f"le livre {self._titre} dans la bibliotheque {self._nom} est emprunté? {self._estdisponible}"
            

if __name__=='__main__':
    livre1=Livres("The Chess Master",True)
    livre2=Livres("Avengers: Doomsday",False)
    livre3=Livres("The five next moves",True)
    livre1.deposer()
    livre1.emprunter()
    livre2.deposer()
    livre2.emprunter()
    livre3.deposer()
    livre3.emprunter()
    