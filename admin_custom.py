from django.contrib import admin
from django.contrib.admin import AdminSite
from django.utils.translation import gettext_lazy as _
from django.urls import resolve

class VigiphosAdminSite(AdminSite):
    site_header = _('Administration VIGIPHOS')
    site_title = _('Site d\'administration VIGIPHOS')
    index_title = _('Tableau de bord')
    
    def each_context(self, request):
        context = super().each_context(request)
        context['site_header'] = self.site_header
        context['site_title'] = self.site_title
        context['site_url'] = '/'
        
        # Ajouter la requête au contexte pour les templates
        context['request'] = request
        
        # Ajouter des informations sur l'URL actuelle
        resolver_match = resolve(request.path_info)
        context['current_app'] = resolver_match.app_name
        context['current_url_name'] = resolver_match.url_name
        
        return context
    
    def get_app_list(self, request, app_label=None):
        """
        Retourne la liste des applications triées et personnalisées
        """
        app_list = super().get_app_list(request, app_label)
        
        # Personnaliser l'ordre des applications si nécessaire
        app_ordering = {
            'auth': 1,
            'incidents': 2,
            'sites': 3,
        }
        
        # Trier les applications selon l'ordre défini
        app_list.sort(key=lambda x: app_ordering.get(x['app_label'], 10))
        
        return app_list

# Créer une instance personnalisée du site d'administration
admin_site = VigiphosAdminSite(name='vigiphos_admin')
