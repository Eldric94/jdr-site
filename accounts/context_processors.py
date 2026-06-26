from core.models import ProfilJoueur
def argent_context(request):

    if request.user.is_authenticated:

        profil = ProfilJoueur.objects.get(utilisateur=request.user)

        argent = profil.afficher_argent()

        return {
            "khelts_platine": argent["platine"],
            "khelts_or": argent["or"],
            "khelts_argent": argent["argent"],
            "khelts_bronze": argent["bronze"],
        }

    return {}