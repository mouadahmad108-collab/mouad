import csv

def suprimer_produit(id_produit):
    lignes = []

    with open("produit.csv","r") as f :
        reader = csv.DictReader(f,delimiter=";")
        for ligne in reader:
            if ligne["id"] != str(id_produit):
                lignes.append(ligne)
    with open("produits.csv", "w", newline="") as f:
        writer= csv.DictWriter(f, fieldnames=["id","nom","quantite","prix"], delimiter=";")
        writer.writeheader()
        writer.writerow(lignes)