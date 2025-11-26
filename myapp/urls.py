from django.conf import settings
from django.urls import path
from django.views.generic import TemplateView

from . import views

urlpatterns = [
    path("", views.welcome_page, name="welcome"),
    path("recruitment-process", views.recruitment_process, name="recruitment_process"),
    path("contact_us", views.contact_us, name="contact_us"),
    path("courses", TemplateView.as_view(template_name="courses.html"), name="courses"),
    path(
        "about_us", TemplateView.as_view(template_name="about_us.html"), name="about_us"
    ),
    path(
        "aviation-profile",
        TemplateView.as_view(template_name="aviation_profile.html"),
        name="aviation_profile",
    ),
    path(
        "training-process/",
        TemplateView.as_view(template_name="training.html"),
        name="training_process",
    ),
    path("testimonials/", views.testimonials, name="testimonials"),
    path("job-posting", views.job_postings, name="job_posting"),
    path("job/<int:job_id>/", views.job_application, name="job_application"),
    path(
        "gallery/", TemplateView.as_view(template_name="gallary.html"), name="gallery"
    ),
]
