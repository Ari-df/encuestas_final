from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('votar/<int:pregunta_id>/', views.votar, name='votar'),
    path('crear/pregunta/', views.crear_pregunta, name='crear_pregunta'),
    path('crear/opcion/', views.crear_opcion, name='crear_opcion'),
    path('resultados/', views.resultados, name='resultados'),
]