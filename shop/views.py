from django.shortcuts import render, redirect, get_object_or_404
from .models import Coffee
from .form import CoffeeForm


def coffee_list(request):
    coffees = Coffee.objects.all()
    return render(request, 'coffee_list.html', {'coffees': coffees})


def add_coffee(request):
    if request.method == "POST":
        form = CoffeeForm(request.POST)
        if form.is_valid():
            form.save() 
            return redirect('coffee_list') 
    else:
        form = CoffeeForm()
    return render(request, 'add_coffee.html', {'form': form})


def update_coffee(request, pk):
    coffee = get_object_or_404(Coffee, pk=pk) # ស្វែងរកកាហ្វេតាម ID (Primary Key) បើគ្មានលោត 404
    if request.method == "POST":
        form = CoffeeForm(request.POST, instance=coffee)
        if form.is_valid():
            form.save()
            return redirect('coffee_list')
    else:
        form = CoffeeForm(instance=coffee)
    return render(request, 'update_coffee.html', {'form': form, 'coffee': coffee})


def delete_coffee(request, pk):
    coffee = get_object_or_404(Coffee, pk=pk)
    if request.method == "POST":
        coffee.delete() 
        return redirect('coffee_list')
    return render(request, 'delete_coffee.html', {'coffee': coffee})