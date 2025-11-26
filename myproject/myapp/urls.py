from django.urls import path
from django.views.generic import TemplateView
from django.conf import settings

from . import views

urlpatterns = [
    path('', views.welcome_page, name='welcome'),
    path('recruitment-process', views.recruitment_process, name='recruitment_process'),
    path('contact_us', TemplateView.as_view(template_name='google_mapp.html', extra_context={'google_maps_api_key': settings.GOOGLE_MAPS_API_KEY}), name='contact_us'),
    path('about_us', TemplateView.as_view(template_name='about_us.html'), name='about_us'),
    path('aviation-profile', TemplateView.as_view(template_name='aviation_profile.html'), name='aviation_profile'),
    path('job-posting', views.job_postings, name='job_posting'),
    path('job/<int:job_id>/', views.job_application, name='job_application'),
]
