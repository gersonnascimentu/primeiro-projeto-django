from django.urls import path
from .views import cadastro_listagem

urlpatterns = [
    path('', cadastro_listagem, name='cadastro_listagem'),
]

