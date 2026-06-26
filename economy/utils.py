def afficher_prix(prix_bronze):

    argent = prix_bronze // 100
    bronze = prix_bronze % 100

    if argent > 0:
        return f"{argent} khelts d'argent {bronze} bronze"

    return f"{bronze} khelts de bronze"