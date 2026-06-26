from django.contrib import admin
from .models import ProfilJoueur


admin.site.register(ProfilJoueur)

from django.contrib import admin

admin.site.site_header = "Les Arcanes d'Yrathil - Administration"
admin.site.site_title = "Les Arcanes d'Yrathil"
admin.site.index_title = "Gestion de l'Empire de Solutrée"