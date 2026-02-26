import csv

def produit_plus_cher():
    max_prix= 0
    produit =None

    with open("produits.csv","r")as f:
        reader = csv.DictReader(f, delimiter=";")
        for ligne in reader:
            prix = int(ligne["prix"])
            if prix > max_prix:
                max_prix = prix
                produit = ligne
    return produit