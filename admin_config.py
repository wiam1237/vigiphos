from django.contrib import admin
from django.contrib.auth.models import Group, User
from django.contrib.auth.admin import GroupAdmin, UserAdmin
from .admin_custom import admin_site

# Désenregistrer les modèles par défaut
admin.site.unregister(Group)
admin.site.unregister(User)

# Enregistrer les modèles avec le site personnalisé
@admin.register(Group, site=admin_site)
class CustomGroupAdmin(GroupAdmin):
    pass

@admin.register(User, site=admin_site)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'groups')

# Importer et enregistrer les modèles de toutes les applications
from incidents.models import Incident, PieceJointe
from planning.models import Planning
from equipments.models import Equipment
from statistics.models import Statistic

admin_site.register(Incident)
admin_site.register(PieceJointe)
admin_site.register(Planning)
admin_site.register(Equipment)
admin_site.register(Statistic)
