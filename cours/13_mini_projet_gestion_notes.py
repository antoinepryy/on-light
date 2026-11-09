"""
Leçon 13 : mini-projet - gestionnaire de notes
==============================================

Ce programme réunit tout ce qu'on a vu :
variables, listes, dictionnaires, conditions, boucles, fonctions, erreurs.

Lancer en mode interactif : python3 13_mini_projet_gestion_notes.py
Lancer la démo sans saisie : python3 13_mini_projet_gestion_notes.py --demo
"""

import sys


def add_grade(gradebook, name, grade):
    """Ajoute une note à un élève (crée l'élève s'il n'existe pas)."""
    if not 0 <= grade <= 20:
        print("La note doit être entre 0 et 20.")
        return
    if name not in gradebook:
        gradebook[name] = []
    gradebook[name].append(grade)
    print(f"Note {grade} ajoutée pour {name}.")


def average(grades):
    if not grades:
        return 0
    return sum(grades) / len(grades)


def get_mention(avg):
    if avg >= 16:
        return "Très bien"
    if avg >= 14:
        return "Bien"
    if avg >= 12:
        return "Assez bien"
    if avg >= 10:
        return "Passable"
    return "Non admis"


def print_report(gradebook):
    if not gradebook:
        print("Aucun élève enregistré.")
        return

    print()
    print(f"{'Élève':<10} {'Notes':<20} {'Moyenne':>7}  Mention")
    print("-" * 50)

    ranking = sorted(gradebook.items(), key=lambda item: average(item[1]), reverse=True)
    for name, grades in ranking:
        avg = average(grades)
        grades_text = ", ".join(str(g) for g in grades)
        print(f"{name:<10} {grades_text:<20} {avg:>7.2f}  {get_mention(avg)}")

    all_grades = [g for grades in gradebook.values() for g in grades]
    print("-" * 50)
    print(f"Moyenne de la classe : {average(all_grades):.2f}")
    print()


def ask_grade():
    """Demande une note jusqu'à obtenir un nombre valide."""
    while True:
        answer = input("Note (0-20) : ")
        try:
            return float(answer)
        except ValueError:
            print("Merci d'entrer un nombre (ex : 14 ou 12.5).")


def run_interactive():
    gradebook = {}

    while True:
        print("1. Ajouter une note")
        print("2. Afficher le bulletin")
        print("3. Quitter")
        choice = input("Choix : ").strip()

        if choice == "1":
            name = input("Nom de l'élève : ").strip().capitalize()
            if name:
                add_grade(gradebook, name, ask_grade())
            else:
                print("Le nom ne peut pas être vide.")
        elif choice == "2":
            print_report(gradebook)
        elif choice == "3":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


def run_demo():
    gradebook = {}
    add_grade(gradebook, "Alice", 15)
    add_grade(gradebook, "Alice", 17)
    add_grade(gradebook, "Bob", 9)
    add_grade(gradebook, "Bob", 12)
    add_grade(gradebook, "Chloé", 19)
    add_grade(gradebook, "Chloé", 25)      # refusée
    print_report(gradebook)


if __name__ == "__main__":
    if "--demo" in sys.argv:
        run_demo()
    else:
        run_interactive()
