from django.urls import path
from . import views

urlpatterns=[
    path('todos/',views.TodosView.as_view(),name ='todo table as list'),
    path('todo/<int:id>/',views.TodoView.as_view(),name ='that todo with #id')
]
