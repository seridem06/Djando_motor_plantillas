from django.shortcuts import redirect, render, get_object_or_404
from .models import Producto, Categoria

def index(request):
    product_list = Producto.objects.order_by('nombre')[:6]  # Corregido objetos y order_by
    context = {
        'product_list': product_list,
        'categorias': Categoria.objects.all()  # Añadido para el menú de categorías
    }
    return render(request, 'tienda/index.html', context)  # Corregido nombre del template

def lista_productos(request):
    productos = Producto.objects.all()
    return render(request, 'tienda/lista_productos.html', {'productos': productos})

def producto_redirect(request):
    primer_producto = Producto.objects.first()
    if primer_producto:
        return redirect('tienda:producto', producto_id=primer_producto.id)
    return redirect('tienda:index')

def producto_general(request):
    return render(request, 'tienda/producto_general.html')

def producto(request, producto_id=None):
    if producto_id is None:
        return redirect('tienda:lista_productos')
    
    product = get_object_or_404(Producto, pk=producto_id)
    return render(request, 'tienda/producto.html', {'product': product})

def categoria(request, categoria_id):
    # Obtiene la categoría específica.
    categoria = get_object_or_404(Categoria, pk=categoria_id)
    # Filtra los productos que pertenecen a esa categoría.
    productos = Producto.objects.filter(categoria=categoria)
    
    # Prepara el contexto, incluyendo AHORA la lista completa de categorías.
    context = {
        'categoria': categoria,
        'productos': productos,
        'categorias': Categoria.objects.all()  # <--- ¡Esta es la línea clave!
    }
    
    return render(request, 'tienda/categoria.html', context)

def tu_vista(request):
    productos = Producto.objects.all()
    categorias = Categoria.objects.all()  # Agrega esta línea
    
    context = {
        'product_list': productos,
        'categorias': categorias  # Agrega esto al contexto
    }
    return render(request, 'tu_template.html', context)