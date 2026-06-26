from django.urls import path
from . import views


urlpatterns = [

    # Boutique NPC
    path(
        "",
        views.shop,
        name="shop"
    ),

    path(
        "ajouter-panier/<int:objet_id>/",
        views.ajouter_panier,
        name="ajouter_panier"
    ),

    path(
        "panier/modifier/<int:item_id>/<str:action>/",
        views.modifier_quantite,
        name="modifier_quantite"
    ),

    path(
        "panier/payer/",
        views.payer_panier,
        name="payer_panier"
    ),


    # Marché joueurs
    path(
        "market/",
        views.shop_joueurs,
        name="shop_joueurs"
    ),

    path(
        "market/acheter/<int:vente_id>/",
        views.acheter_vente,
        name="acheter_vente"
    ),


    # Vente depuis inventaire
    path(
        "inventaire/vendre/<int:inventaire_id>/",
        views.vendre_objet,
        name="vendre_objet"
    ),

    path(
        "market/vendre/<int:inventaire_id>/",
        views.vendre_objet,
        name="vendre_objet"
),


    path(
        "market/mettre-en-vente/",
        views.mettre_en_vente,
        name="mettre_en_vente"
),

    path(
        "market/",
        views.shop_joueurs,
        name="shop_joueurs"
),
]