from django.urls import path
from . import views

urlpatterns=[
    path('tftliste/',views.TaballefeldtypenView.as_view(),name='Datenbanktabelle als Liste'),
    path('tft/<int:id>/',views.TabftdatensatzView.as_view(),name='Datensatz mit einer existierenden id')
]
