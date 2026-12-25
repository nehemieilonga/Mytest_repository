# Mytest_repository

Dépôt d'entraînement personnel pour revoir les notions de POO en Python et le cours.

## Arborescence
- `POO/Banque_heritage.py` : héritage (`CompteBancaire` / `CompteEpargne`), `super()`, propriétés en lecture seule et surcharge de `__str__`.
- `POO/Bibliotheque.py` : agrégation/composition (`Bibliotheque` / `Livres`), gardes-fous à l'ajout et délégation d'état.
- `POO/JeuxNoel.py` : simulation inspirée de *Jungle* (`ABC`, `Entite` / `Personnage` / `Ressource`, composition de `Cheminee`, agrégation d'`Enfant`, surcharge de `__eq__` et boucle de tours).

## Exécution
Depuis la racine du dépôt :
    python POO/Banque_heritage.py
    python POO/Bibliotheque.py
    python POO/JeuxNoel.py

## Notions révisées
- Encapsulation (attributs protégés `_`, `@property`)
- Héritage, abstraction (`ABC`, `@abstractmethod`) et polymorphisme
- Relations UML (composition, agrégation, dépendance, cardinalités)
- Méthodes magiques (`__str__`, `__eq__`) et gardes-fous (`isinstance`)

## Statut
Brouillon d'étude — entraînement individuel.
