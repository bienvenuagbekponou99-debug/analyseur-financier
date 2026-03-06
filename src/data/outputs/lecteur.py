import pandas as pd

def lire_ficher(chemin_ficher):
    if chemin_ficher.endswith(".xlsx"):
       print("Lecteur Excel...")
       donnees = pd.read_excel(chemin_ficher)
    elif chemin_ficher .endswith(".csv"):
        print("Lecteur CSV...")
        donnees =pd.read_csv(chemin_ficher)
    else:
        raise ValueError("Format non supporte.Utiliser .xlsx ou .csv")
    print("Ficher charge !")
    return donnees

def nettoyer_donnees(donnees):
    donnees = donnees.dropna(how="all")
    donnees.columns = donnees.columns.str.lower().str.strip()
    colonnes_requises = ["mois","revenus","depenses"]
    for col in colonnes_requises:
        if col not in donnees.columns:
            raise ValueError("Colonne manquante:" + col)
    donnees["revenus"] = pd.to_numeric(donnees["revenus"],errors ="coerce").fillna(0)
    donnees["depenses"] = pd.to_numeric(donnees["depenses"],errors="coerce").fillna(0)
    print("Donness nettoyees !")
    return donnees

