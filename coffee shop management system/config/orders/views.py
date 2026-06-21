from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from menu.models import CoffeeMenu, Category
from .models import Order, OrderItem
import json

def pos_view(request):
    categories = Category.objects.all()
    menus = CoffeeMenu.objects.filter(is_available=True)
    return render(request, 'orders/pos.html', {'categories': categories, 'menus': menus})

def place_order(request):
    if request.method == "POST":
        data = json.loads(request.body)
        cart = data.get('cart', [])
        
        order = Order.objects.create(
            customer_name=data.get('customer_name', 'General'),
            table_number=data.get('table_number', 'T-01'),
            status='Completed'
        )
        
        subtotal = 0
        for item in cart:
            menu = CoffeeMenu.objects.get(id=item['id'])
            qty = int(item['quantity'])
            subtotal += float(menu.price) * qty
            OrderItem.objects.create(order=order, menu_item=menu, quantity=qty, price=menu.price)
            
        order.total_amount = subtotal + (subtotal * 0.10) # គិតបញ្ចូល VAT 10%
        order.save()
        return JsonResponse({'success': True, 'order_id': order.id})

def invoice_view(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    
    # 🎯 គណនាតម្លៃសរុប (Subtotal) ពីទំនិញទាំងអស់ក្នុង Order
    subtotal = sum(item.price * item.quantity for item in order.items.all())
    
    vat = float(subtotal) * 0.10
    total_bill = float(subtotal) + vat
    
    # 🎯 ដំណោះស្រាយ៖ ប្តូរមកប្រើ 'invoice.html' ធម្មតា (លុបពាក្យ orders/ ចេញ) ដើម្បីកុំឱ្យលោត Error រកមិនឃើញទំព័រ
    return render(request, 'invoice.html', {
        'order': order, 
        'subtotal': subtotal, 
        'vat': vat,
        'total_bill': total_bill
    })