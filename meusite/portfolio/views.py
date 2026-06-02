from django.shortcuts import render
from core import models
from .models import Certificado, Projeto
def home(request):
    perfil = models.Perfil.objects.first()
    certificados = Certificado.objects.all()
    return render(request, 'portfolio/home.html', {"perfil":perfil,'certificados':certificados})



def projetos(request):
    projeto = Projeto.objects.all()
    return render(request, 'portfolio/projetos.html', {"projetos":projeto})

def contato(request):
    return render(request, 'portfolio/contato.html')

