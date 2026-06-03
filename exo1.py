import random

def jeu_hasard():
    # l'utilisateur saisie un nombre aleatoire compris entre 1 et 150
    nombre_secret = random.randint(1, 150)
    print("l'utilisateur saisie un nombre entre 1 et 150. Essaie de le deviner !")

    while True:
        try:
            # Demandes à l'utilisateur de saisir un nombre
            saisie = int(input("Veuillez inserer un nombre : "))
            
            if saisie < nombre_secret:
                print("Le nombre saisi est inferieure ! Essaie encore.")
            elif saisie > nombre_secret:
                print("Le nombre saisi est superieure ! Essaie encore.")
            else:
                print("Felicitation ! Tu as trouvé le nombre exact.")
                break
        except ValueError:
            print("Veuillez inserer un nombre valide s'il vous plait.")

# Lancer le jeu
jeu_hasard()
