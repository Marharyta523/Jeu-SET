# Jeu-SET

Automatiser la recherche des SET parmi 12 cartes tirées aléatoirement
On commence par créer les 81 cartes du jeu en associant les quatre caractéristiques : couleur, forme, remplissage et nombre de symboles. Chaque caractéristique est représentée par un chiffre.
Ensuite, il sélectionne 12 cartes au hasard parmi les 81 cartes créées.
On vérifie toutes les combinaisons de trois cartes pour déterminer si elles forment un SET. Pour cela, on additionne les valeurs de chaque caractéristique et vérifie que le reste de la division par 3 est égal à 0. Enfin, il affiche les SET trouvés.
