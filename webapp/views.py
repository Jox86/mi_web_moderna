# webapp/views.py
from django.shortcuts import render, get_object_or_404
from .models import Proyecto
from django.shortcuts import render

def inicio(request):
    """Vista principal del portafolio"""
    # Datos de ejemplo para las habilidades
    skills = [
        {'name': 'Python & Django', 'percentage': 95},
        {'name': 'JavaScript & React', 'percentage': 90},
        {'name': 'Base de Datos', 'percentage': 88},
        {'name': 'HTML5 & CSS3', 'percentage': 98},
        {'name': 'DevOps & Docker', 'percentage': 82},
        {'name': 'UI/UX Design', 'percentage': 85},
    ]

    # Datos de ejemplo para servicios
    services = [
        {'icon': 'fas fa-code', 'title': 'Frontend', 'description': 'React, Vue, HTML5, CSS3, SASS'},
        {'icon': 'fas fa-server', 'title': 'Backend', 'description': 'Django, Node.js, REST APIs'},
        {'icon': 'fas fa-database', 'title': 'Bases de Datos', 'description': 'PostgreSQL, MongoDB, Redis'},
        {'icon': 'fas fa-cloud', 'title': 'Cloud & DevOps', 'description': 'AWS, Docker, CI/CD, Nginx'},
    ]
    
    context = {
        'skills': skills,
        'services': services,
    }
    
    return render(request, 'webapp/inicio.html', context)

def detalle_proyecto(request, proyecto_id):
    """Vista para ver los detalles de un proyecto específico."""
    proyecto = get_object_or_404(Proyecto, id=proyecto_id)
    context = {'proyecto': proyecto}
    return render(request, 'webapp/detalle_proyecto.html', context)
