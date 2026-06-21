from django.shortcuts import render
from orders.models import Order
from menu.models import CoffeeMenu
from django.db.models import Sum
from datetime import date

def dashboard_view(request):
    total_orders = Order.objects.count()
    total_menus = CoffeeMenu.objects.count()
    today_revenue = Order.objects.filter(created_at__date=date.today(), status='Completed').aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    recent_orders = Order.objects.order_by('-created_at')[:5]
    
    # 🎯 កែប្រែត្រង់បន្ទាត់នេះ៖ ដូរពី 'dashboard/index.html' មកជា 'index.html' វិញ
    return render(request, 'index.html', {
        'total_orders': total_orders, 
        'total_menus': total_menus, 
        'today_revenue': today_revenue, 
        'recent_orders': recent_orders
    })