# bulletin-notes
Programme Python qui calcule la moyenne pondérée d'un étudiant, sa mention et sa décision.

## Lancer le programme

```
python bulletin.py
```

## Lancer les tests

```
python tests.py
```

## Règles de calcul

- Moyenne pondérée : (somme des note x coefficient) / (somme des coefficients)
- Mention : 16 et plus : Très bien ; 14 et plus : Bien ; 12 et plus : Assez bien ; 10 et plus : Passable ; sinon Ajourné
- Admission : moyenne supérieure ou égale à 10 et aucune note inférieure à 5 (note éliminatoire)