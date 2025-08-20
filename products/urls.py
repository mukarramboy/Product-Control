from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-product/', views.add_product, name='add_product'),
    path('stock-entry/', views.stock_entry, name='stock_entry'),
    path('sale-entry/', views.sale_entry, name='sale_entry'),
    path('return-entry/', views.return_entry, name='return_entry'),
    path("analysis/", views.analysis_view, name="analysis"),
]