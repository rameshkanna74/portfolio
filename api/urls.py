# api/urls.py
from django.urls import path
from . import views

app_name = 'api'

urlpatterns = [
    path('contact/', views.contact_form, name='contact'),
    path('resume/', views.download_resume, name='resume'),
]