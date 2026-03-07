from flask import Flask, render_template, request
import sys
sys.path.append("src/data/outputs")
from lecteur import lire_fichier, nettoyer_donnees
from analyseur import analyser
import os, shutil

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    resultats = None
    if request.method == "POST":
        fichier = request.files["fichier"]
        chemin = "uploads/" + fichier.filename
        os.makedirs("uploads", exist_ok=True)
        fichier.save(chemin)
        donnees = lire_fichier(chemin)
        donnees = nettoyer_donnees(donnees)
        resultats = analyser(donnees)
        os.makedirs("static", exist_ok=True)
        shutil.copy("src/data/outputs/graphique.png", "static/graphique.png")
    return render_template("index.html", resultats=resultats)

if __name__ == "__main__":
    app.run(debug=True)