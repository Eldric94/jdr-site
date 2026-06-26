from django.db import models
from django.contrib.auth.models import User


class ProfilJoueur(models.Model):
    utilisateur = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    khelts_bronze = models.IntegerField(default=0)

    possede_taverne = models.BooleanField(default=False)

class ProfilJoueur(models.Model):
    utilisateur = models.OneToOneField(User, on_delete=models.CASCADE)

    khelts_bronze = models.IntegerField(default=0)

    def afficher_argent(self):
        bronze = self.khelts_bronze

        platine = bronze // 100000
        reste = bronze % 100000

        or_ = reste // 10000
        reste = reste % 10000

        argent = reste // 100
        bronze_final = reste % 100

        return {
            "platine": platine,
            "or": or_,
            "argent": argent,
            "bronze": bronze_final
        }
    def afficher_khelts_propre(self, montant_bronze):

        platine = montant_bronze // 100000
        reste = montant_bronze % 100000

        or_ = reste // 10000
        reste = reste % 10000

        argent = reste // 100
        bronze = reste % 100

        if platine > 0:
            return f"{platine} platine {or_} or {argent} argent {bronze} bronze"

        if or_ > 0:
            return f"{or_} or {argent} argent {bronze} bronze"

        if argent > 0:
            return f"{argent} khelts d'argent {bronze} bronze"

        return f"{bronze} khelts de bronze"


    def __str__(self):
        return self.utilisateur.username

    def split_money(self, total):
        platine = total // 100000
        reste = total % 100000

        or_ = reste // 10000
        reste = reste % 10000

        argent = reste // 100
        bronze = reste % 100

        return {
            "platine": platine,
            "or": or_,
            "argent": argent,
            "bronze": bronze
        }

    def format_money(self, total):
        m = self.split_money(total)

        if m["platine"]:
            return f'{m["platine"]} platine {m["or"]} or {m["argent"]} argent {m["bronze"]} bronze'
        if m["or"]:
            return f'{m["or"]} or {m["argent"]} argent {m["bronze"]} bronze'
        if m["argent"]:
            return f'{m["argent"]} argent {m["bronze"]} bronze'
        return f'{m["bronze"]} bronze'
    
    def afficher_khelts_propre(self, montant_bronze):

        platine = montant_bronze // 100000
        reste = montant_bronze % 100000

        or_ = reste // 10000
        reste = reste % 10000

        argent = reste // 100
        bronze = reste % 100

        if platine > 0:
            return f"{platine} platine {or_} or {argent} argent {bronze} bronze"

        if or_ > 0:
            return f"{or_} or {argent} argent {bronze} bronze"

        if argent > 0:
            return f"{argent} khelts d'argent {bronze} bronze"

        return f"{bronze} khelts de bronze"