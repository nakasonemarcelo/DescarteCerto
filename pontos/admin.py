from django.contrib import admin
from .models import PontoColeta

admin.site.register(PontoColeta)
class PontoColetaAdmin(admin.ModelAdmin):
    list_display = (
        'nome',
        'endereco',
        'latitude',
        'longitude',
    )