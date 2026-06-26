from django.urls import path
from . import views

urlpatterns = [
    path("", views.liste_sujets, name="forum"),
    path("sujet/nouveau/", views.creer_sujet, name="creer_sujet"),
    path("sujet/<int:sujet_id>/", views.detail_sujet, name="detail_sujet"),
]