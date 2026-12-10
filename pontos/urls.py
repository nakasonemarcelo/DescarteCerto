from django.urls import path

from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('pontos-de-coleta/', views.inicio, name='pontos_de_coleta'),
    path('residuos-permitidos/', views.residuos_permitidos, name='residuos_permitidos'),
    path('denuncia/', views.denuncia, name='denuncia'),
    path('analytics/', views.analytics, name='analytics'),
    path('ponto/<int:id>/', views.detalhes, name='detalhes'),
    path('buscar/', views.buscar, name='buscar'),
]