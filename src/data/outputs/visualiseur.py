import matplotlib.pyplot as plt

def creer_graphiques(donnees, resultats):
    mois = donnees["mois"]
    revenus = donnees["revenus"]
    depenses = donnees["depenses"]

    plt.figure(figsize=(10,5))
    plt.bar(mois, revenus, color="green",label="Revenus")
    plt.bar(mois, depenses, color="red",label="Depenses", alpha=0.7)
    plt.title("Revenus vs Depenses par mois")
    plt.xlabel("Mois")
    plt.ylabel("Montant")
    plt.legend()
    plt.tight_layout()
    plt.savefig("src/data/outputs/graphique.png")
    plt.show()
    print("Graphique sauvegarde !")
