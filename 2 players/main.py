from os import system

def game(mot, player, difficulty):
    print(f"{player} à toi de jouer ! Trouve le mot directement ou en le débloquant lettre par lettre !")
    mot_trouve = []  # Erreur corrigée : une chaîne est immuable, on utilise une liste modifiable
    for i in range(len(mot)):
        mot_trouve.append("_")  # On ajoute un tiret par lettre à deviner
    print("".join(mot_trouve))  # La liste est convertie en chaîne pour l'affichage
    nbr_essai = 0
    lettre_essai = ""
    win = 0
    while win == 0:
        nbr_essai=nbr_essai+1
        lettre_essai = input("").lower()
        if len(lettre_essai) == 1:
            for i in range(len(mot)):
                if mot[i] == lettre_essai and mot_trouve[i] == "_":
                    mot_trouve[i] = lettre_essai  # Erreur corrigée : l'affectation par index fonctionne sur une liste
            print("Vous avez trouvé une lettre !")
            print("".join(mot_trouve))  # Conversion de la liste en chaîne pour l'affichage
        elif lettre_essai == mot:
            win = 1
        elif nbr_essai >= difficulty:
            win = 2
    if win == 1:
        print(f"Vous avez gagné en {nbr_essai} essais ! Le mot était bien {mot}")
    elif win == 2:
        print(f"Vous avez perdu :( . Le mot était {mot}")

print("Bienvenue dans le jeu du Pendu !")
print("C'est un jeu à deux joueurs lorsqu'il y a marqué votre nom c'est à toi de jouer !")
player1 = input("Entre ton nom joueur 1 : ")
player2 = input("Entre ton nom joueur 2 : ")
mot = input(f"[{player1}] Entre ton mot : ").lower()
difficulty = int(input(f"[{player1}] Choisi la difficulté (le nombre d'essais permis) :"))
if difficulty <= 0:
    print("Le nombre d'essais permis doit être strictement supérieur à 0 !")
    exit(0)
system("cls")
game(mot, player2, difficulty)