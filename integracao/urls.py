from django.urls import path
from . import views

urlpatterns = [
    path('consulta-cep/<str:cep>/', views.buscar_cep, name='buscar_cep'),
]
