from django.urls import path

from . import api

urlpatterns = [
    path('', api.properties_list, name='properties_list'),
    path('<uuid:pk>/', api.properties_detail, name='properties_detail'),
    path('create/', api.create_property, name='create_property'),
    path('<uuid:pk>/book/', api.book_property, name='book_property'),
    path('<uuid:pk>/reservations/',
         api.property_reservations,
         name='property_reservations'),
    path('<uuid:pk>/toggle_favorite/',
         api.toggle_favorite,
         name='api_toggle_favorite'),
]
