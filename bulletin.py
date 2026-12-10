def mention(moy):
    """Renvoie la mention correspondant à la moyenne."""
    if moy >= 16:
        return "Très bien"
    elif moy >= 14:
        return "Bien"
    elif moy >= 12:
        return "Assez bien"
    elif moy >= 10:
        return "Passable"
    else:
        return "Ajourné"


def moyenne(notes, coefs):
    """Renvoie la moyenne pondérée des notes."""
    total_points = 0
    total_coefs = 0
    for i in range(len(notes)):
        total_points = total_points + notes[i] * coefs[i]
        total_coefs = total_coefs + coefs[i]
    return total_points / total_coefs


def est_admis(notes, moy):
    """True si moy >= 10 et aucune note n'est inférieure à 5."""
    if moy < 10:
        return False
    for note in notes:
        if note < 5:
            return False
    return True


def saisir_note(matiere):
    """Demande une note et recommence tant qu'elle n'est pas valide."""
    while True:
        texte = input(f"Note en {matiere} (0-20) : ")
        try:
            note = float(texte)
            if 0 <= note <= 20:
                return note
            else:
                print("Note invalide : entrez un nombre entre 0 et 20.")
        except ValueError:
            print("Note invalide : entrez un nombre entre 0 et 20.")


def main():
    matieres = ["Python", "Statistiques", "UML", "Microservices"]
    coefs = [3, 2, 2, 3]
    notes = []
    for m in matieres:
        notes.append(saisir_note(m))
    moy = moyenne(notes, coefs)
    print("-" * 30)
    print(f"Moyenne : {moy:.2f}")
    print("Mention :", mention(moy))
    print("Décision :", "Admis" if est_admis(notes, moy) else "Ajourné")


if __name__ == "__main__":
    main()