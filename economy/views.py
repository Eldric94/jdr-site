from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction

from core.models import ProfilJoueur
from characters.models import Personnage

from .models import Objet, Inventaire, Panier, PanierItem, Vente


def get_profil(request):
    return get_object_or_404(
        ProfilJoueur,
        utilisateur=request.user
    )


# =========================
# SHOP NPC
# =========================

@login_required
def shop(request):

    profil = get_profil(request)

    personnage = get_object_or_404(
        Personnage,
        proprietaire=profil
    )

    panier, _ = Panier.objects.get_or_create(
        personnage=personnage
    )

    items = panier.items.select_related("objet")

    total = sum(
        item.objet.prix * item.quantite
        for item in items
    )

    return render(request, "economy/shop.html", {
        "objets": Objet.objects.all(),
        "items": items,
        "total": total,
        "total_affiche": profil.format_money(total),
        "argent": profil.afficher_argent(),
    })


# =========================
# AJOUT PANIER
# =========================

@login_required
def ajouter_panier(request, objet_id):

    profil = get_profil(request)

    personnage = get_object_or_404(
        Personnage,
        proprietaire=profil
    )

    objet = get_object_or_404(
        Objet,
        id=objet_id
    )


    panier, _ = Panier.objects.get_or_create(
        personnage=personnage
    )


    item, _ = PanierItem.objects.get_or_create(
        panier=panier,
        objet=objet,
        defaults={
            "quantite":0
        }
    )


    if item.quantite < objet.stock:
        item.quantite += 1
        item.save()


    return redirect("shop")



# =========================
# MODIFIER PANIER
# =========================

@login_required
def modifier_quantite(request, item_id, action):

    item = get_object_or_404(
        PanierItem,
        id=item_id
    )


    if action == "plus":

        if item.quantite < item.objet.stock:
            item.quantite += 1
            item.save()


    if action == "moins":

        item.quantite -= 1

        if item.quantite <= 0:
            item.delete()
        else:
            item.save()


    return redirect("shop")



# =========================
# ACHAT PANIER
# =========================

@login_required
@transaction.atomic
def payer_panier(request):

    profil = get_profil(request)

    personnage = get_object_or_404(
        Personnage,
        proprietaire=profil
    )


    panier, _ = Panier.objects.get_or_create(
        personnage=personnage
    )


    items = panier.items.all()


    total = sum(
        i.objet.prix * i.quantite
        for i in items
    )


    if profil.khelts_bronze < total:

        messages.error(
            request,
            "Pas assez de khelts"
        )

        return redirect("shop")


    profil.khelts_bronze -= total
    profil.save()


    for item in items:

        inventaire, _ = Inventaire.objects.get_or_create(
            personnage=personnage,
            objet=item.objet,
            defaults={
                "quantite":0
            }
        )


        inventaire.quantite += item.quantite
        inventaire.save()


        item.objet.stock -= item.quantite
        item.objet.save()



    items.delete()


    return redirect("shop")



# =========================
# MARCHE JOUEURS
# =========================


@login_required
def shop_joueurs(request):

    ventes = Vente.objects.filter(
        en_cours=True
    )


    return render(
        request,
        "economy/shop_joueurs.html",
        {
            "ventes": ventes
        }
    )



@login_required
def acheter_vente(request, vente_id):

    vente = get_object_or_404(
        Vente,
        id=vente_id
    )


    profil_acheteur = get_profil(request)


    acheteur = get_object_or_404(
        Personnage,
        proprietaire=profil_acheteur
    )


    vendeur = vente.vendeur


    profil_vendeur = vendeur.proprietaire



    prix_total = vente.prix * vente.quantite


    if profil_acheteur.khelts_bronze < prix_total:

        messages.error(
            request,
            "Pas assez d'argent"
        )

        return redirect("shop_joueurs")



    profil_acheteur.khelts_bronze -= prix_total

    profil_vendeur.khelts_bronze += prix_total


    profil_acheteur.save()
    profil_vendeur.save()



    inv, _ = Inventaire.objects.get_or_create(
        personnage=acheteur,
        objet=vente.objet,
        defaults={
            "quantite":0
        }
    )


    inv.quantite += vente.quantite
    inv.save()



    vente.en_cours=False
    vente.save()


    return redirect("shop_joueurs")



# =========================
# VENDRE OBJET
# =========================


@login_required
def vendre_objet(request, inventaire_id):

    profil = get_profil(request)


    personnage = get_object_or_404(
        Personnage,
        proprietaire=profil
    )


    item = get_object_or_404(
        Inventaire,
        id=inventaire_id,
        personnage=personnage
    )


    if request.method=="POST":

        prix=int(request.POST["prix"])
        quantite=int(request.POST["quantite"])


        if quantite <= item.quantite:

            Vente.objects.create(
                vendeur=personnage,
                objet=item.objet,
                prix=prix,
                quantite=quantite
            )


            item.quantite -= quantite


            if item.quantite==0:
                item.delete()
            else:
                item.save()


            return redirect("shop_joueurs")



    return render(
        request,
        "economy/vendre.html",
        {
            "item":item
        }
    )

@login_required
def mettre_en_vente(request):

    profil = get_profil(request)

    personnage = get_object_or_404(
        Personnage,
        proprietaire=profil
    )


    inventaire = Inventaire.objects.filter(
        personnage=personnage,
        quantite__gt=0
    )


    if request.method == "POST":

        inventaire_id = request.POST["inventaire"]

        prix = int(
            request.POST["prix"]
        )

        quantite = int(
            request.POST["quantite"]
        )

        description = request.POST["description"]


        item = get_object_or_404(
            Inventaire,
            id=inventaire_id,
            personnage=personnage
        )


        if quantite > item.quantite:
            messages.error(
                request,
                "Quantité impossible"
            )
            return redirect(
                "mettre_en_vente"
            )


        Vente.objects.create(
            vendeur=personnage,
            objet=item.objet,
            quantite=quantite,
            prix=prix,
            description=description
        )


        item.quantite -= quantite


        if item.quantite <= 0:
            item.delete()

        else:
            item.save()


        messages.success(
            request,
            "Objet mis en vente !"
        )


        return redirect(
            "shop_joueurs"
        )


    return render(
        request,
        "economy/mettre_en_vente.html",
        {
            "inventaire": inventaire
        }
    )