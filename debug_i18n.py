from django.conf import settings
from django.http import JsonResponse
from django.utils.translation import get_language, get_language_info
from django.utils.functional import Promise
from pathlib import PosixPath
import json

def debug_i18n(request):
    """Vue de débogage pour vérifier la configuration i18n"""
    # Fonction pour convertir les objets non sérialisables
    def json_serial(obj):
        if isinstance(obj, PosixPath):
            return str(obj)
        elif isinstance(obj, Promise):
            return str(obj)
        elif hasattr(obj, '__dict__'):
            return obj.__dict__
        return str(obj)  # Fallback pour les autres types non sérialisables

    data = {
        'current_language': get_language(),
        'language_info': get_language_info(get_language()),
        'active_language': request.LANGUAGE_CODE if hasattr(request, 'LANGUAGE_CODE') else 'N/A',
        'languages': [
            {
                'code': code,
                'name': name,
                'is_active': code == get_language(),
                'info': get_language_info(code)
            }
            for code, name in settings.LANGUAGES
        ],
        'locale_paths': [str(path) for path in settings.LOCALE_PATHS],
        'session_language': request.session.get('django_language', 'Non défini'),
        'cookies': {
            'language': request.COOKIES.get(settings.LANGUAGE_COOKIE_NAME, 'Non défini'),
        },
        'settings': {
            'LANGUAGE_CODE': settings.LANGUAGE_CODE,
            'USE_I18N': settings.USE_I18N,
            'LOCALE_PATHS': [str(path) for path in settings.LOCALE_PATHS],
            'LANGUAGES': settings.LANGUAGES,
        },
        'request_meta': {
            'HTTP_ACCEPT_LANGUAGE': request.META.get('HTTP_ACCEPT_LANGUAGE', 'Non défini'),
        },
    }
    
    # Utilisation de json.dumps avec le sérialiseur personnalisé
    json_data = json.dumps(data, default=json_serial, indent=2, ensure_ascii=False)
    return JsonResponse(json.loads(json_data), json_dumps_params={'indent': 2, 'ensure_ascii': False})