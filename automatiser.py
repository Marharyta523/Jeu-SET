import random
from itertools import combinations

couleurs = [0, 1, 2]
formes = [3, 4, 5]
remplissages = [6, 7, 8]
nombre = [9, 10, -1]

cartes = []
total_set = 0
nb_jeu_execute = 0

for i in range(0, 100000):
    for a in range(3):
        for b in range(3):
            for c in range(3):
                for d in range(3):

                    numero = str(couleurs[a]) + str(formes[b]) + str(remplissages[c]) + str(nombre[d])
                    caracteristiques = (a, b, c, d)

                    cartes.append((numero, caracteristiques))

    print("Nombre total de cartes :", len(cartes))

    tirage = random.sample(cartes, 12)

    print("Les 12 cartes selectionnees :")

    for carte in tirage:
        print(carte[0])

    def un_set(carte1, carte2, carte3):

        for i in range(4):

            somme = (carte1[1][i] + carte2[1][i] + carte3[1][i]) % 3 # chaque caractéristique d'un SET doit être soit identique sur les trois cartes, soit différente sur les trois cartes
    # Si le reste est égal à 0, la caractéristique respecte la règle. Si le reste est différent de 0, les trois cartes ne forment pas un SET.

            if somme != 0:
                return False

        return True

    sets = []

    for groupe in combinations(tirage, 3):

        if un_set(groupe[0], groupe[1], groupe[2]):
            sets.append(groupe)

    new_sets = []
    for setc in sets:
        new_setc = []
        for v in setc:
            new_v = []
            for num in v[0]:
                match num:
                    case "0": new_v.append("rouge")
                    case "1": new_v.append("vert")
                    case "2": new_v.append("bleu")

                    case "3": new_v.append("carré")
                    case "4": new_v.append("rectangle")
                    case "5": new_v.append("triangle")

                    case "6": new_v.append("remplis")
                    case "7": new_v.append("hachuré")
                    case "8": new_v.append("vide")

                    case "9": new_v.append("un")
                    case "10": new_v.append("deux")
                    case "-1": new_v.append("trois")



            new_setc.append([new_v])

        new_sets.append(new_setc)



    print("Nombre de SET trouves :", len(sets))

    total_set += len(sets)
    nb_jeu_execute += 1



    for groupe in new_sets:
        print(groupe[0][0], groupe[1][0], groupe[2][0])


moyenne = total_set / nb_jeu_execute
print(moyenne)
