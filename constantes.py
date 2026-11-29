
COULEURS = ["red", "blue", "green", "yellow"]
COLONNES = ["Vitesse", "Taille chaise", "Longueur câble", "Temps trajet", "Capacité"]

#Différentes constantes pour combler un manque dans le CSV de OpenSkiData
TEMPS_EMBARQUEMENTS_CSV = {2: 3.0, 3: 3.2, 4: 3.6, 5:4.0, 6: 4.0, 7:4.2, 8: 4.5, 9:5.0, 10: 5.0} #Calcul approximatif basé sur moyennes pour pouvoir utiliser la classe Chairlift (Temps d'embarquement). source : https://www.strmtg.developpement-durable.gouv.fr/en/chairlift-continuous-movement-unidirectional-a131.html?lang=en
DIST_ENTRE_CHAISES_CSV = 20

BORNES = dict(zip(COLONNES, [[1,10], [1, 10], [1, 9000], [1, 1500], [1, 3500]])) #Trouvé avec les maximums du csv et en faisant des tests de création

#Nombre de remontées, sera dans le OptionMenu correspondant, ici 4 et plus de rentre pas dans la taille de mon écran, modifier celle-ci pour avoir accès à plus. 2 doit être le minimum.
NOMBRES_LIFTS = ["2","3"]