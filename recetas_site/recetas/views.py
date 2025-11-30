from django.shortcuts import render, get_object_or_404, redirect
from .models import Receta

def inicio(request):
    recetas = Receta.objects.all()[:3]  # últimas recetas
    return render(request, 'inicio.html', {'recetas': recetas})

def lista_recetas(request):
    recetas = Receta.objects.all()
    return render(request, 'lista_recetas.html', {'recetas': recetas})

def detalle_receta(request, id):
    receta = get_object_or_404(Receta, id=id)
    return render(request, "detalle_receta.html", {"receta": receta})

def contacto(request):
    if request.method == 'POST':
        if not request.POST.get('mensaje'):
            return render(request, 'contacto.html', {'error': True})
        return redirect('mensaje_enviado')
    return render(request, 'contacto.html')

def mensaje_enviado(request):
    return render(request, 'mensaje_enviado.html') 