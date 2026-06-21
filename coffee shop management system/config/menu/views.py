from django.shortcuts import render, redirect
from .models import CoffeeMenu, Category  # 🎯 ត្រូវប្រាកដថាបាន import ទាំង CoffeeMenu និង Category
from .forms import CoffeeMenuForm
from django.http import JsonResponse


def add_menu(request):
    if request.method == "POST":
        name = request.POST.get('name')
        price = request.POST.get('price')
        category_name = request.POST.get('category')  # ទទួលបានពាក្យ "Coffee", "Tea" ...
        image = request.FILES.get('image')

        if name and price:
            # 🎯 ដំណោះស្រាយ៖ ស្វែងរក ឬបង្កើត Object Category ពិតប្រាកដពី Database សិន
            # (សូមផ្ទៀងផ្ទាត់ឈ្មោះ field 'name' ក្នុង model Category របស់បង បើប្រើពាក្យផ្សេងដូចជា title សូមប្តូរ name=category_name ទៅតាមនោះ)
            category_obj, created = Category.objects.get_or_create(name=category_name)

            # រក្សាទុកទិន្នន័យដោយយក Object របស់ Category ទៅហុចឱ្យ field category
            CoffeeMenu.objects.create(
                name=name,
                price=price,
                category=category_obj,  # ✨ ហុចជា Category Instance ពិតប្រាកដ
                image=image
            )
            return redirect('pos_view') # ឬឈ្មោះ url ទៅកាន់ទំព័រលក់ POS របស់បង
            
    else:
        form = CoffeeMenuForm()
        
    return render(request, 'menu/add_menu.html', {'form': form})
def delete_menu(request, menu_id):
    if request.method == "POST":
        item = CoffeeMenu.objects.get(id=menu_id)
        item.delete()
        return JsonResponse({'success': True})