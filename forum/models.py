from django.db import models
from django.contrib.auth.models import User

class Sujet(models.Model):
    titre = models.CharField(max_length=200)
    createur = models.ForeignKey(User, on_delete=models.CASCADE)
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titre


class Message(models.Model):
    sujet = models.ForeignKey(Sujet, on_delete=models.CASCADE, related_name="messages")
    auteur = models.ForeignKey(User, on_delete=models.CASCADE)
    contenu = models.TextField()
    date_creation = models.DateTimeField(auto_now_add=True)
