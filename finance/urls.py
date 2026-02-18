# finance/urls.py
from django.urls import path
from . import views

app_name = 'finance'

urlpatterns = [
    # Asosiy sahifa - ham dashboard, ham payment_list sifatida ishlaydi
    path('', views.payment_list, name='finance_dashboard'), 
    path('payments/', views.payment_list, name='payment_list'), # BU QATORNI QO'SHING
    
    path('invoices/', views.invoice_list, name='invoice_list'),
    path('invoices/<int:id>/', views.invoice_detail, name='invoice_detail'),
    path('payments/<int:id>/', views.payment_detail, name='payment_detail'),
    path('reports/', views.reports, name='reports'),
]