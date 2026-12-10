from django.db import models
from residuos.models import Residuo

class PontoColeta(models.Model):
    nome = models.CharField(max_length=200)
    endereco = models.TextField()
    horario_funcionamento = models.CharField(max_length=200)
    descricao = models.TextField(blank=True)
    residuos_aceitos = models.ManyToManyField(Residuo, blank=True)

    def __str__(self):
        return self.nome