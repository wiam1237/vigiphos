from django.contrib import admin
from .models import MessageContact


@admin.register(MessageContact)
class MessageContactAdmin(admin.ModelAdmin):
    list_display = ['nom_complet', 'email', 'sujet', 'priorite', 'urgent', 'date_creation', 'lu', 'traite']
    list_filter = ['sujet', 'priorite', 'urgent', 'lu', 'traite', 'date_creation']
    search_fields = ['prenom', 'nom', 'email', 'message']
    readonly_fields = ['date_creation']
    list_editable = ['lu', 'traite']
    change_list_template = 'admin/gestion_intervention/messagecontact/change_list.html'
    
    fieldsets = (
        ('Informations de l\'expéditeur', {
            'fields': ('prenom', 'nom', 'email', 'telephone')
        }),
        ('Contenu du message', {
            'fields': ('sujet', 'priorite', 'message', 'urgent')
        }),
        ('Métadonnées', {
            'fields': ('date_creation', 'lu', 'traite'),
            'classes': ('collapse',)
        }),
    )
    
    def nom_complet(self, obj):
        return obj.nom_complet
    nom_complet.short_description = 'Nom complet'
    
    def get_queryset(self, request):
        return super().get_queryset(request).order_by('-date_creation') 
    
    def changelist_view(self, request, extra_context=None):
        # Compter les messages non lus
        messages_non_lus = MessageContact.objects.filter(lu=False).count()
        messages_urgents = MessageContact.objects.filter(urgent=True, lu=False).count()
        
        extra_context = extra_context or {}
        extra_context['messages_non_lus'] = messages_non_lus
        extra_context['messages_urgents'] = messages_urgents
        
        return super().changelist_view(request, extra_context) 