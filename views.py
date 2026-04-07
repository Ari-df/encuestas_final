from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Pregunta, Opcion
from .forms import PreguntaForm, OpcionForm

def index(request):
    preguntas = Pregunta.objects.all()
    return render(request, 'encuestas/index.html', {'preguntas': preguntas})

def votar(request, pregunta_id):
    pregunta = get_object_or_404(Pregunta, pk=pregunta_id)
    if request.method == 'POST':
        opcion_id = request.POST.get('opcion')
        if opcion_id:
            opcion = get_object_or_404(Opcion, pk=opcion_id)
            opcion.votos += 1
            opcion.save()
            return redirect('index')
    return render(request, 'encuestas/votar.html', {'pregunta': pregunta})

def crear_pregunta(request):
    if request.method == 'POST':
        form = PreguntaForm(request.POST)
        if form.is_valid():
            pregunta = form.save()
            messages.success(request, f'✅ Pregunta "{pregunta.texto}" creada.')
            return redirect('crear_opcion')
    else:
        form = PreguntaForm()
    return render(request, 'encuestas/crear_pregunta.html', {'form': form})

def crear_opcion(request):
    if request.method == 'POST':
        form = OpcionForm(request.POST)
        if form.is_valid():
            opcion = form.save()
            total_opciones = opcion.pregunta.opciones.count()
            if total_opciones < 2:
                messages.warning(request, f'⚠️ Esta encuesta tiene {total_opciones} opción. Se necesitan mínimo 2.')
            else:
                messages.success(request, f'✅ Candidato "{opcion.texto}" agregado. Total: {total_opciones}.')
            return redirect('crear_opcion')
    else:
        form = OpcionForm()
    preguntas = Pregunta.objects.prefetch_related('opciones').all()
    return render(request, 'encuestas/crear_opcion.html', {'form': form, 'preguntas': preguntas})

def resultados(request):
    preguntas = Pregunta.objects.prefetch_related('opciones').all()
    datos = []
    for pregunta in preguntas:
        total_votos = sum(op.votos for op in pregunta.opciones.all())
        opciones_con_pct = []
        for opcion in pregunta.opciones.all().order_by('-votos'):
            porcentaje = (opcion.votos / total_votos * 100) if total_votos > 0 else 0
            opciones_con_pct.append({
                'texto': opcion.texto,
                'votos': opcion.votos,
                'porcentaje': round(porcentaje, 1),
            })
        datos.append({
            'pregunta': pregunta,
            'total_votos': total_votos,
            'opciones': opciones_con_pct,
        })
    return render(request, 'encuestas/resultados.html', {'datos': datos})