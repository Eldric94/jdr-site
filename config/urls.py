"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

def home(request):
    return HttpResponse("""
        <h1>🎮 JDR Online</h1>
        <p>Bienvenue dans le monde</p>

        <a href='/accounts/login/'>Connexion</a><br>
        <a href='/accounts/register/'>Inscription</a>
    """)

urlpatterns = [
    path('', home),
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
]

urlpatterns = [
    path("admin/", admin.site.urls),
    path("shop/", include("economy.urls")),
]
from accounts.views import dashboard
urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="home"),
    path("accounts/", include("accounts.urls")),
    path("shop/", include("economy.urls")),
    path("forum/", include("forum.urls")),
    path("forum/", include("forum.urls")),
]