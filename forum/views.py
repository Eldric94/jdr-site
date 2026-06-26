from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Sujet, Message


def liste_sujets(request):
    sujets = Sujet.objects.all().order_by("-date_creation")
    return render(request, "forum/liste.html", {"sujets": sujets})


@login_required
def creer_sujet(request):

    if request.method == "POST":
        titre = request.POST.get("titre")

        sujet = Sujet.objects.create(
            titre=titre,
            createur=request.user
        )

        return redirect("detail_sujet", sujet_id=sujet.id)

    return render(request, "forum/creer_sujet.html")


def detail_sujet(request, sujet_id):

    sujet = get_object_or_404(Sujet, id=sujet_id)
    messages = sujet.messages.all().order_by("date_creation")

    if request.method == "POST":
        contenu = request.POST.get("contenu")

        if request.user.is_authenticated:
            Message.objects.create(
                sujet=sujet,
                auteur=request.user,
                contenu=contenu
            )

        return redirect("detail_sujet", sujet_id=sujet.id)

    return render(request, "forum/detail.html", {
        "sujet": sujet,
        "messages": messages
    })