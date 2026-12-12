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


## Choix faits

- Note éliminatoire : le seuil est 5, comme dans l'énoncé. Une note strictement inférieure à 5 empêche l'admission, même si la moyenne est bonne. Une note de 5 pile est acceptée.
- Saisie invalide : si l'utilisateur tape du texte (par exemple abc), une note négative ou une note supérieure à 20, le programme affiche un message d'erreur et redemande la note, jusqu'à ce qu'elle soit valide.
- Arrondi : la moyenne est calculée sans arrondi, puis affichée avec 2 chiffres après la virgule. La mention et la décision utilisent la moyenne exacte, pas la moyenne arrondie.


## Ce que j'ai appris

La fonction saisir_note() était un peu difficile à cause de la syntaxe (try/except, les deux-points, l'indentation).
J'ai appris à utiliser les f-strings et la ligne `if __name__ == "__main__":`.
Ce qui m'a aidée : tester chaque fonction dans Jupyter avant de la mettre dans le fichier.

