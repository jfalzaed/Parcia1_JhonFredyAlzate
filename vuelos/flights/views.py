from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .forms import FlightForm
from .models import Flight
from django.db.models import Avg


def index(request):
    return render(request, 'index.html')

def registrar_vuelo(request):
    if request.method == 'POST':
        form = FlightForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_vuelos')
    else:
        form = FlightForm()
    return render(request, 'flights/registrar_vuelo.html', {'form': form})


def listar_vuelos(request):
    vuelos = Flight.objects.all().order_by("precio")
    return render(request, "flights/listar_vuelos.html", {"vuelos": vuelos})

def estadisticas_vuelos(request):
    nacionales = Flight.objects.filter(tipo="Nacional").count()
    internacionales = Flight.objects.filter(tipo="Internacional").count()
    
    promedio_nacionales = Flight.objects.filter(tipo="Nacional").aggregate(prom=Avg("precio"))["prom"]
    
    contexto = {
        "nacionales": nacionales,
        "internacionales": internacionales,
        "promedio_nacionales": promedio_nacionales
    }
    return render(request, "flights/estadisticas.html", contexto)