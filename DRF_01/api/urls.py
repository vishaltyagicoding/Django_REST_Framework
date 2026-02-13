from .views import item_list, item_create, item_update, item_delete
from django.urls import path

urlpatterns = [
    path('items/', item_list, name='item-list'),
    path('items/add/', item_create, name='item-create'),
    path('items/<int:pk>/update/', item_update, name='item-update'),
    path('items/<int:pk>/delete/', item_delete, name='item-delete'),
]