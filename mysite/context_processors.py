from django.conf import settings


def settings_values(request):
    """Expose selected settings to all templates."""
    return {
        "GOOGLE_ANALYTICS_ID": getattr(settings, "GOOGLE_ANALYTICS_ID", ""),
        "SITE_NAME": getattr(settings, "SITE_NAME", "AspiraGlory"),
    }
