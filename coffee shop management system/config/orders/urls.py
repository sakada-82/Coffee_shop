from django.urls import path
from . import views
urlpatterns = [
    path('', views.pos_view, name='pos_view'),
    path('place-order/', views.place_order, name='place_order'),
    path('invoice/<int:order_id>/', views.invoice_view, name='invoice_view'),
]