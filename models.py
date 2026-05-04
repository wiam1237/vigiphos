from django.db import models
from django.utils.translation import gettext_lazy as _


class MessageContact(models.Model):
    """Modèle pour les messages de contact"""
    
    PRIORITE_CHOICES = [
        ('low', _('Basse')),
        ('medium', _('Normale')),
        ('high', _('Haute')),
        ('urgent', _('Urgente')),
    ]
    
    SUJET_CHOICES = [
        ('support', _('Support technique')),
        ('bug', _('Signalement de bug')),
        ('feature', _('Demande de fonctionnalité')),
        ('account', _('Problème de compte')),
        ('other', _('Autre')),
    ]
    
    # Informations de l'expéditeur
    prenom = models.CharField(max_length=100, verbose_name=_("Prénom"))
    nom = models.CharField(max_length=100, verbose_name=_("Nom"))
    email = models.EmailField(verbose_name=_("Email"))
    telephone = models.CharField(max_length=20, blank=True, null=True, verbose_name=_("Téléphone"))
    
    # Contenu du message
    sujet = models.CharField(max_length=20, choices=SUJET_CHOICES, verbose_name=_("Sujet"))
    priorite = models.CharField(max_length=10, choices=PRIORITE_CHOICES, default='medium', verbose_name=_("Priorité"))
    message = models.TextField(verbose_name=_("Message"))
    urgent = models.BooleanField(default=False, verbose_name=_("Intervention urgente"))
    
    # Métadonnées
    date_creation = models.DateTimeField(auto_now_add=True, verbose_name=_("Date de création"))
    lu = models.BooleanField(default=False, verbose_name=_("Lu"))
    traite = models.BooleanField(default=False, verbose_name=_("Traité"))
    
    class Meta:
        ordering = ['-date_creation']
        verbose_name = _("Message de contact")
        verbose_name_plural = _("Messages de contact")
    
    def __str__(self):
        return f"Message de {self.prenom} {self.nom} - {self.get_sujet_display()}"
    
    @property
    def nom_complet(self):
        return f"{self.prenom} {self.nom}"
    
    @property
    def est_urgent(self):
        return self.urgent or self.priorite in ['high', 'urgent'] 