import sys
sys. path.append("src/data/outputs")

from lecteur import lire_ficher,nettoyer_donnees
from analyseur import analyser

print("---ANALYSEUR FINANCIER---")
donnees_brutes = lire_ficher("src/data/donnees_test.csv")
donnees_propres = nettoyer_donnees(donnees_brutes)
resultats = analyser(donnees_propres)

print("---ANALYSE TERMINEE---")
from visualiseur import creer_graphiques
creer_graphiques(donnees_propres, resultats)