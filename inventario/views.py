from django.shortcuts import render, redirect
from .forms import ProductoForm
from .models import Producto

def index(request):
    if request.method == "POST":
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("index")  # recargar la página
    else:
        form = ProductoForm()

    productos = Producto.objects.all()  # listar productos ya guardados
    return render(request, "inventario/index.html", {"form": form, "productos": productos})

def stock(request):
    return render(request, "inventario/stock.html")