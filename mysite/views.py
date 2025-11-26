from django.shortcuts import render
from django.conf import settings
import os

def site_home(request):
    # If there is a welcome.html somewhere in the project, render it.
    # Fall back to a simple template provided by Django if not found.
    template_name = None
    # Use TEMPLATE_SEARCH_DIR if settings detected it
    tdir = getattr(settings, 'TEMPLATE_SEARCH_DIR', None)
    if tdir:
        candidate = os.path.join(tdir, 'welcome.html')
        if os.path.exists(candidate):
            # Render by template name; TEMPLATE_SEARCH_DIR was added to
            # TEMPLATES['DIRS'] so the engine can find 'welcome.html'.
            return render(request, 'welcome.html')

    # fallback: let Django show its default page by raising 404 to let default handler show
    from django.http import HttpResponse
    return HttpResponse('<h1>Site root</h1><p>No `welcome.html` found to render.</p>')
