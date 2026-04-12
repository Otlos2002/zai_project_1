from django.urls import path
from .views import CarListView, CarCreateView, CarUpdateView, CarDeleteView

urlpatterns = [
    path('', CarListView.as_view(), name='car-list'),
    path('add/', CarCreateView.as_view(), name='car-add'),
    path('<int:pk>/edit/', CarUpdateView.as_view(), name='car-edit'),
    path('<int:pk>/delete/', CarDeleteView.as_view(), name='car-delete'),
]