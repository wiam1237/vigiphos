from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
# from django.utils.translation import gettext_lazy as _, activate, get_language  # Supprimé - français uniquement
from django.contrib import messages
from django.http import JsonResponse
# from django.utils import translation  # Supprimé
from .models import MessageContact
from incidents.models import Notification
from users.models import User


def aide(request):
    """Vue pour la page d'aide"""
    # Empêcher les administrateurs d'accéder à cette page
    if request.user.is_authenticated and (request.user.is_superuser or getattr(request.user, 'role', None) == 'admin'):
        from django.contrib import messages
        messages.error(request, "Cette page n'est pas accessible aux administrateurs.")
        return redirect('incidents:home')
    
    context = {
        'page_title': 'Aide',  # Texte en français directement
        'redirect_to': request.get_full_path(),
    }
    return render(request, 'aide.html', context)


def contact(request):
    """Vue pour la page de contact"""
    # Permettre aux administrateurs d'accéder à cette page pour les tests
    # if request.user.is_authenticated and (request.user.is_superuser or getattr(request.user, 'role', None) == 'admin'):
    #     from django.contrib import messages
    #     messages.error(request, "Cette page n'est pas accessible aux administrateurs.")
    #     return redirect('incidents:home')
    
    if request.method == 'POST':
        try:
            # Récupérer les données du formulaire
            prenom = request.POST.get('firstName')
            nom = request.POST.get('lastName')
            email = request.POST.get('email')
            telephone = request.POST.get('phone', '')
            sujet = request.POST.get('subject')
            priorite = request.POST.get('priority', 'medium')
            message_text = request.POST.get('message')
            urgent = request.POST.get('urgent') == 'on'
            
            # Créer le message de contact
            message_contact = MessageContact.objects.create(
                prenom=prenom,
                nom=nom,
                email=email,
                telephone=telephone,
                sujet=sujet,
                priorite=priorite,
                message=message_text,
                urgent=urgent
            )
            
            # Créer une notification pour tous les administrateurs
            Notification.creer_notification_nouveau_message_contact(message_contact)
            
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({
                    'success': True,
                    'message': 'Votre message a été envoyé avec succès ! Nous vous répondrons dans les plus brefs délais.'
                })
            else:
                messages.success(request, 'Votre message a été envoyé avec succès ! Nous vous répondrons dans les plus brefs délais.')
                return redirect('contact')
                
        except Exception as e:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({
                    'success': False,
                    'message': f'Erreur lors de l\'envoi du message : {str(e)}'
                })
            else:
                messages.error(request, f'Erreur lors de l\'envoi du message : {str(e)}')
    
    context = {
        'page_title': 'Contact',  # Texte en français directement
        'redirect_to': request.get_full_path(),
    }
    return render(request, 'contact.html', context) 