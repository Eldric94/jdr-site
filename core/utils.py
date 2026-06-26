from core.models import ProfilJoueur
from django.shortcuts import get_object_or_404

def get_profil(user):
    return get_object_or_404(ProfilJoueur, utilisateur=user)