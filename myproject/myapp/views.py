from django.shortcuts import render
from django.conf import settings


# Minimal view implementations that render the templates present in the
# project's template directory. These are intentionally simple wrappers
# so the app's `urls.py` can be used without needing the original deep
# nested view implementations.

def welcome_page(request):
	return render(request, 'welcome.html')


def job_postings(request):
	return render(request, 'job_posting_list.html')


def job_application(request, job_id=None):
	return render(request, 'job_application.html', {'job_id': job_id})


def recruitment_process(request):
	return render(request, 'recruitment_process.html')

