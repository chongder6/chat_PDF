from django.urls import path
from . import views


app_name = 'tracker'


urlpatterns = [
    path('', views.index, name='index'),
    path('progress/', views.progress, name='progress'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]