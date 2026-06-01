from django.shortcuts import render, redirect, get_object_or_404
from .models import Category, Car
from .forms import CategoryForm, CarForm


def home(request):
    categories = Category.objects.all()

    query = request.GET.get('q')

    cars = Car.objects.filter(is_active=True)

    if query:
        cars = cars.filter(name__icontains=query)

    context = {
        'categories': categories,
        'cars': cars
    }

    return render(request, 'shop/home.html', context)


def category_detail(request, pk):
    categories = Category.objects.all()

    category = get_object_or_404(Category, pk=pk)

    cars = Car.objects.filter(category=category)

    context = {
        'categories': categories,
        'category': category,
        'cars': cars
    }

    return render(request, 'shop/category_detail.html', context)


def car_detail(request, pk):
    categories = Category.objects.all()

    car = get_object_or_404(Car, pk=pk)

    context = {
        'categories': categories,
        'car': car
    }

    return render(request, 'shop/car_detail.html', context)




def category_create(request):
    form = CategoryForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('home')

    return render(request, 'shop/form.html', {'form': form})


def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk)

    form = CategoryForm(request.POST or None, instance=category)

    if form.is_valid():
        form.save()
        return redirect('home')

    return render(request, 'shop/form.html', {'form': form})


def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)

    category.delete()

    return redirect('home')



def car_create(request):
    form = CarForm(request.POST or None, request.FILES or None)

    if form.is_valid():
        form.save()
        return redirect('home')

    return render(request, 'shop/form.html', {'form': form})


def car_update(request, pk):
    car = get_object_or_404(Car, pk=pk)

    form = CarForm(request.POST or None, request.FILES or None, instance=car)

    if form.is_valid():
        form.save()
        return redirect('home')

    return render(request, 'shop/form.html', {'form': form})


def car_delete(request, pk):
    car = get_object_or_404(Car, pk=pk)

    car.delete()

    return redirect('home')