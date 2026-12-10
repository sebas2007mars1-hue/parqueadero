from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_acudientes, name='lista_acudientes'),
]