from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .forms import RegisterForm
from core.models import ProfilJoueur
from django.db import IntegrityError
from django.contrib.auth.decorators import login_required
from characters.models import Personnage
from economy.models import Inventaire
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from core.models import ProfilJoueur
from characters.models import Personnage
from economy.models import Inventaire
from economy.models import Inventaire
from characters.models import Personnage
from django.contrib.auth.decorators import login_required
from django.shortcuts import render


def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        password_confirm = request.POST.get("password_confirm")

        if password != password_confirm:
            return render(request, "register.html", {
                "error": "Les mots de passe ne correspondent pas"
            })

        try:
            user = User.objects.create_user(username=username, password=password)
        except IntegrityError:
            return render(request, "register.html", {
                "error": "Ce nom d'utilisateur est déjà utilisé"
            })

        ProfilJoueur.objects.create(utilisateur=user)

        login(request, user)

        return redirect("dashboard")

    return render(request, "register.html")



def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("dashboard")

    return render(request, "login.html")


def logout_view(request):
    logout(request)
    return redirect("login")

@login_required
def dashboard(request):

    profil, created = ProfilJoueur.objects.get_or_create(
        utilisateur=request.user
    )

    try:
        personnage = Personnage.objects.get(proprietaire=profil)
    except Personnage.DoesNotExist:
        personnage = None

    inventaire = []
    if personnage:
        inventaire = Inventaire.objects.filter(personnage=personnage)

    argent = profil.afficher_argent()

    return render(request, "dashboard.html", {
        "profil": profil,
        "personnage": personnage,
        "inventaire": inventaire,
        "argent": argent,
    })

from django.contrib import messages


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("dashboard")
        else:
            messages.error(request, "Pseudo ou mot de passe incorrect")

    return render(request, "login.html")

from django.shortcuts import render

def home(request):
    return render(request, "home.html")


@login_required
def inventaire(request):

    profil = request.user.profiljoueur
    personnage = Personnage.objects.get(proprietaire=profil)

    items = Inventaire.objects.filter(personnage=personnage)

    return render(request, "accounts/inventaire.html", {
        "items": items
    })