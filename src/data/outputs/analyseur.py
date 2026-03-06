def analyser(donnees):
    resultats = {}
    resultats["total_revenus"] = donnees["revenus"].sum()
    resultats["total_depenses"] = donnees["depenses"].sum()
    resultats["benefice"] = resultats["total_revenus"] - resultats["total_depenses"]
    resultats["moyenne_revenus"] = donnees["revenus"].mean()
    resultats["moyenne_depenses"] = donnees["depenses"].mean()


    print("---RESULTATS---")
    print("Total revenus:",resultats["total_revenus"])
    print("Total depenses:",resultats["total_depenses"])
    print("Benefice:",resultats["benefice"])
    print("Moyenne revenus:",resultats["moyenne_revenus"])

    return resultats