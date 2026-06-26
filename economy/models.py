from django.db import models
from characters.models import Personnage


class Objet(models.Model):
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    prix = models.IntegerField(default=0)
    stock = models.IntegerField(default=1)

    RARETE_CHOICES = [
        ("commun", "Commun"),
        ("rare", "Rare"),
        ("heroique", "Héroïque"),
        ("legendaire", "Légendaire"),
        ("unique", "Unique"),
    ]

    rarete = models.CharField(max_length=20, choices=RARETE_CHOICES)
    

    def __str__(self):
        return self.nom
    
    def prix_affiche(self):
        if self.prix >= 100:
            return f"{self.prix // 100} khelts d'argent"
        return f"{self.prix} khelts de bronze"


class Inventaire(models.Model):
    personnage = models.ForeignKey(Personnage, on_delete=models.CASCADE)
    objet = models.ForeignKey(Objet, on_delete=models.CASCADE)
    quantite = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.objet.nom} x{self.quantite}"
    class Meta:
        unique_together = ("personnage", "objet")


class Panier(models.Model):
    personnage = models.OneToOneField(Personnage, on_delete=models.CASCADE)


class PanierItem(models.Model):

    panier = models.ForeignKey(
        Panier,
        on_delete=models.CASCADE,
        related_name="items"
    )

    objet = models.ForeignKey(
        Objet,
        on_delete=models.CASCADE
    )

    quantite = models.IntegerField(
        default=1
    )


    def peut_augmenter(self):

        return self.quantite < self.objet.stock

class Vente(models.Model):

    vendeur = models.ForeignKey(
        "characters.Personnage",
        on_delete=models.CASCADE
    )

    objet = models.ForeignKey(
        "Objet",
        on_delete=models.CASCADE
    )

    quantite = models.IntegerField(default=1)

    prix = models.IntegerField()

    description = models.TextField(
        blank=True
    )

    en_cours = models.BooleanField(
        default=True
    )

    date_creation = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):
        return f"{self.objet.nom} - {self.prix}"