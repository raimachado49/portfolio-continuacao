from django.db import models
from django.conf import settings

# Create your models here.

class Perfil(models.Model):
    nome = models.CharField(max_length=75)
    descricao = models.TextField(max_length=500)
    curso = models.CharField(max_length=75)
    periodo = models.CharField(max_length=10)
    email = models.EmailField(max_length=255)
    git = models.URLField(max_length=255)
    linked = models.URLField(max_length=255)
    imagem = models.ImageField(upload_to='perfil/', null=True, blank=True)

    def __str__(self):
        return self.nome
    
    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='perfil',
        null=True,
        blank=True,
    )

    class Meta:
        verbose_name = 'Perfil Pessoal'
        verbose_name_plural = 'Perfis Pessoais'
    