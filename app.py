from flask import Flask, render_template, request, redirect
import json

# instanciation de l'application fdlask, le slide 101
app = Flask(__name__)

# liste de dictionnaires persons, avec ses attributs nom, prenom, points, le slide 32
persons = [
    {"nom": "nom1", "prenom": "prenom1", "points": 5},
    {"nom": "nom2", "prenom": "prenom2", "points": 10},
    {"nom": "nom3", "prenom": "prenom3", "points": 15},
]


def resume():
    points = 0
    for p in persons:
        # operateur += , le slide 34
        points += p["points"]
    # len() donne le nom delements, retourn un dictioaire, le slide 31
    return {"lignes": len(persons), "points": points}


# route / : la fonction est liee a l'URL par le decorateur @app.route, vu dans le slide 101
@app.route("/")
def index():
    r = resume()
    # render_template retourne un document html,les slides 113 et 116
    return render_template("index.html", persons=persons, lignes=r["lignes"], points=r["points"])


# route /formAdd : affiche le formulaire d'ajout, methode GET, le slide 124
@app.route("/formAdd", methods=["GET"])
def formAdd():
    return render_template("formAdd.html")


# route /addPerson : recoit les donnees du formulaire, methode post, vu dans le slide 131
@app.route("/addPerson", methods=["POST"])
def addPerson():

    nom = request.form["nom"].strip()
    prenom = request.form["prenom"].strip()
    points = request.form["points"].strip()

    if nom != "" and prenom != "" and points.isdigit():
        persons.append({"nom": nom, "prenom": prenom, "points": int(points)})

    return redirect("/")


# route /formDelete : affiche le formulaire de suppression, methode GET, vu dans le slide 124
@app.route("/formDelete", methods=["GET"])
def formDelete():
    return render_template("formDelete.html")


# route /deletePerson : recoit l'id, methode POST, le slide 131
@app.route("/deletePerson", methods=["POST"])
def deletePerson():

    id = request.form["id"].strip()
    if id.isdigit() and 1 <= int(id) <= len(persons):
        persons.pop(int(id) - 1)
    return redirect("/")


@app.route("/dataJson", methods=["GET"])
def dataJson():
    r = resume()
    contenu = {"data": persons, "lignes": r["lignes"], "points": r["points"]}
    return render_template("dataJson.html", contenu=json.dumps(contenu, indent=2))


if __name__ == "__main__":
    app.run(debug=True)