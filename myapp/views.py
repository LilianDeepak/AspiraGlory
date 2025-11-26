from django.conf import settings
from django.core.cache import cache
from django.core.mail import send_mail, EmailMessage
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from django.shortcuts import render
from django.utils.html import strip_tags
from django.utils.text import get_valid_filename

# Minimal view implementations that render the templates present in the
# project's template directory. These are intentionally simple wrappers
# so the app's `urls.py` can be used without needing the original deep
# nested view implementations.


def welcome_page(request):
    return render(request, "welcome.html")


def job_postings(request):
    return render(request, "job_posting_list.html")


def job_application(request, job_id=None):
    return render(request, "job_application.html", {"job_id": job_id})


def recruitment_process(request):
    return render(request, "recruitment_process.html")


def testimonials(request):
    return render(request, "testimonial.html")


def contact_us(request):
    context = {"google_maps_api_key": getattr(settings, "GOOGLE_MAPS_API_KEY", "")}

    if request.method == "POST":
        # Honeypot field to trap bots
        honeypot = (request.POST.get("website") or "").strip()

        # Basic rate limiting: one submission per CONTACT_RATE_LIMIT_SECONDS per IP
        ip = request.META.get("HTTP_X_FORWARDED_FOR", "").split(",")[0] or request.META.get("REMOTE_ADDR", "unknown")
        rate_key = f"contact_rate:{ip}"
        if cache.get(rate_key):
            context["contact_error"] = "You are sending messages too quickly. Please wait a minute and try again."
            return render(request, "google_mapp.html", context)

        # Sanitize and collect form inputs
        form = {
            "name": strip_tags((request.POST.get("name") or "").strip()),
            "email": strip_tags((request.POST.get("email") or "").strip()),
            "phone": strip_tags((request.POST.get("phone") or "").strip()),
            "message": strip_tags((request.POST.get("message") or "").strip()),
        }
        errors = {}

        # Honeypot trip indicates spam
        if honeypot:
            errors["name"] = "Invalid submission."

        if not form["name"]:
            errors["name"] = "Full name is required"
        if not form["email"]:
            errors["email"] = "Email is required"
        if not form["message"]:
            errors["message"] = "Message is required"

        # Validate email format
        if form["email"]:
            try:
                validate_email(form["email"])
            except ValidationError:
                errors["email"] = "Please enter a valid email address"

        if errors:
            context["errors"] = errors
            context["form"] = form
            context["contact_error"] = "Please correct the highlighted fields."
        else:
            subject = f"[{getattr(settings, 'SITE_NAME', 'AspiraGlory')}] Contact Form: {form['name']}"
            body = (
                f"Message from contact form on {getattr(settings, 'SITE_NAME', 'AspiraGlory')}\n\n"
                f"Name: {form['name']}\n"
                f"Email: {form['email']}\n"
                f"Phone: {form['phone']}\n\n"
                f"Message:\n{form['message']}"
            )

            recipients = getattr(settings, "CONTACT_EMAIL_RECIPIENTS", [])
            if not recipients:
                default_recipient = getattr(settings, "EMAIL_HOST_USER", "")
                if default_recipient:
                    recipients = [default_recipient]
            if not recipients:
                default_from = getattr(settings, "DEFAULT_FROM_EMAIL", "")
                if default_from:
                    recipients = [default_from]

            if recipients:
                try:
                    # Build email and handle optional attachment securely
                    msg = EmailMessage(
                        subject,
                        body,
                        getattr(settings, "DEFAULT_FROM_EMAIL", None),
                        recipients,
                        reply_to=[form["email"]] if form["email"] else None,
                    )

                    attachment = request.FILES.get("attachment")
                    if attachment:
                        max_bytes = getattr(settings, "CONTACT_ATTACHMENT_MAX_BYTES", 5 * 1024 * 1024)
                        allowed_types = set(getattr(settings, "CONTACT_ATTACHMENT_ALLOWED_TYPES", []))
                        if attachment.size > max_bytes:
                            raise ValueError("Attachment is too large. Maximum size is 5 MB.")
                        if allowed_types and attachment.content_type not in allowed_types:
                            raise ValueError("Unsupported attachment type.")
                        safe_name = get_valid_filename(attachment.name)
                        msg.attach(safe_name, attachment.read(), attachment.content_type)

                    msg.send(fail_silently=False)
                    # Set rate limit on success to prevent rapid repeat submissions
                    cache.set(rate_key, True, timeout=getattr(settings, "CONTACT_RATE_LIMIT_SECONDS", 60))
                    context["contact_success"] = True
                except Exception:
                    context["contact_error"] = "Could not send email. Please try again later."
                    context["form"] = form
            else:
                context["contact_error"] = "Email is not configured. Please set EMAIL_HOST_USER or CONTACT_EMAIL_RECIPIENTS."
                context["form"] = form

    return render(request, "google_mapp.html", context)
