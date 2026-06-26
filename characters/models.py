from django.db import models
from core.models import ProfilJoueur


class Personnage(models.Model):
    nom = models.CharField(max_length=100)

    race = models.CharField(max_length=50)

    classe = models.CharField(max_length=50)

    description = models.TextField()

    avatar = models.CharField(max_length=255, blank=True, null=True)

    proprietaire = models.ForeignKey(
    ProfilJoueur,
    on_delete=models.CASCADE,
    related_name="personnage"
    )

    def __str__(self):
        return self.nom
