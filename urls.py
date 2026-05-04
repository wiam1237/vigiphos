"""
URL configuration for gestion_intervention project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path, include
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.conf import settings
from django.conf.urls.static import static
# from django.conf.urls.i18n import i18n_patterns  # Supprimé - français uniquement
from django.views.generic import TemplateView
from django.contrib.auth import views as auth_views
# from django.utils.translation import gettext_lazy as _  # Supprimé
from django.contrib.messages.views import SuccessMessageMixin
from users.views import register
# from .debug_i18n import debug_i18n  # Supprimé

# Importer le site d'administration personnalisé
from .admin_custom import admin_site

# Vue personnalisée pour le logout admin
def admin_logout_and_redirect(request):
    from django.contrib.auth import logout
    logout(request)
    return redirect('/admin/login/')

# Remplacer le site admin par défaut par notre version personnalisée
admin.site = admin_site

# Import de la vue de connexion personnalisée
from users.views import CustomLoginView, custom_logout
# Import des vues générales
from .views import aide, contact
# from .views import set_language  # Supprimé - français uniquement

urlpatterns = [
    path('admin/logout/', admin_logout_and_redirect, name='admin-logout'),
    # path('i18n/', include('django.conf.urls.i18n')),  # Supprimé - français uniquement
    # path('debug/i18n/', debug_i18n, name='debug_i18n'),  # Supprimé
    # path('set-language/', set_language, name='set_language'),  # Supprimé
]

# URLs d'authentification
urlpatterns += [
    path('accounts/login/', CustomLoginView.as_view(), name='login'),
    path('accounts/logout/', custom_logout, name='logout'),
    path('accounts/register/', register, name='register'),
]

# URLs principales de l'application (français uniquement)
urlpatterns += [
    # Pages générales
    path('aide/', aide, name='aide'),
    path('contact/', contact, name='contact'),
    # Inclure les URLs des incidents avec un namespace unique
    path('', include('incidents.urls', namespace='incidents')),
    # Inclure les URLs des utilisateurs
    path('', include('users.urls', namespace='users')),
    # Inclure les URLs des équipements
    path('equipements/', include('equipements.urls', namespace='equipements')),
    # Password reset URLs
    path('password_reset/', auth_views.PasswordResetView.as_view(template_name='registration/password_reset_form.html'), name='password_reset'),
    path('password_reset/done/', auth_views.PasswordResetDoneView.as_view(template_name='registration/password_reset_done.html'), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='registration/password_reset_confirm.html'), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(template_name='registration/password_reset_complete.html'), name='password_reset_complete'),
]

# En mode développement, servir les fichiers statiques et médias via le serveur de développement Django
if settings.DEBUG:
    from django.contrib.staticfiles.urls import staticfiles_urlpatterns
    urlpatterns += staticfiles_urlpatterns()
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
