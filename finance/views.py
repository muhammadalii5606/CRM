from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Invoice, Payment
from students.models import Student
from courses.models import Course
from django.db.models import Sum
from datetime import datetime

@login_required
def payment_list(request):
    payments = Payment.objects.all().order_by('-created_at')[:50]
    total_paid = Payment.objects.aggregate(total=Sum('amount'))['total'] or 0
    
    # Qo'shimcha statistikalar
    paid_count = Payment.objects.count()
    pending_count = Invoice.objects.filter(status='pending').count()
    
    context = {
        'payments': payments,
        'total_paid': total_paid,
        'paid_count': paid_count,       # Yangi
        'pending_count': pending_count, # Yangi
        'active_tab': 'finance',
    }
    return render(request, 'finance/payments.html', context)

@login_required
def invoice_list(request):
    invoices = Invoice.objects.all().order_by('-created_at')
    
    # Statistikalar
    total_invoices = invoices.count()
    pending_invoices = invoices.filter(status='pending').count()
    paid_invoices = invoices.filter(status='paid').count()
    total_amount = invoices.aggregate(total=Sum('amount'))['total'] or 0
    
    context = {
        'invoices': invoices,
        'total_invoices': total_invoices,
        'pending_invoices': pending_invoices,
        'paid_invoices': paid_invoices,
        'total_amount': total_amount,
        'active_tab': 'finance',
    }
    return render(request, 'finance/invoices.html', context)

@login_required
def invoice_detail(request, id):
    invoice = get_object_or_404(Invoice, id=id)
    
    context = {
        'invoice': invoice,
        'active_tab': 'finance',
    }
    return render(request, 'finance/invoice_detail.html', context)

@login_required
def payment_detail(request, id):
    payment = get_object_or_404(Payment, id=id)
    
    context = {
        'payment': payment,
        'active_tab': 'finance',
    }
    return render(request, 'finance/payment_detail.html', context)

@login_required
def reports(request):
    # Oylik daromad
    current_year = datetime.now().year
    monthly_data = []
    
    for month in range(1, 13):
        monthly_payments = Payment.objects.filter(
            created_at__year=current_year,
            created_at__month=month
        ).aggregate(total=Sum('amount'))['total'] or 0
        
        monthly_data.append({
            'month': month,
            'amount': monthly_payments
        })
    
    # To'lov holatlari
    status_data = {
        'pending': Invoice.objects.filter(status='pending').count(),
        'paid': Invoice.objects.filter(status='paid').count(),
        'overdue': Invoice.objects.filter(status='overdue').count(),
    }
    
    context = {
        'monthly_data': monthly_data,
        'status_data': status_data,
        'active_tab': 'finance',
    }
    return render(request, 'finance/reports.html', context)