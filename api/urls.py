from django.urls import include, path

from . import views

urlpatterns = [
    path('', include('api.yasg')),
    path('transactions/', views.transactions, name='transactions'),
    path('statistics/', views.statistics, name='statistics'),
]
