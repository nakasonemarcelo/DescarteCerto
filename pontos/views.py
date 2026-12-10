import json
import unicodedata
from pathlib import Path

from django.db.models import Q
from django.shortcuts import render, get_object_or_404

from .models import PontoColeta
from residuos.models import Residuo

MATERIAIS_RECICLAVEIS = frozenset({
    'papel',
    'papelao',
    'plastico',
    'vidro',
    'aluminio',
    'cobre',
    'latao',
    'ferro',
    'zinco',
    'prata',
    'ouro',
})


def normalizar_termo(termo):
    termo_sem_acentos = unicodedata.normalize('NFKD', termo.casefold())
    return ''.join(
        caractere
        for caractere in termo_sem_acentos
        if not unicodedata.combining(caractere)
    ).strip()


def inicio(request):
    pontos = PontoColeta.objects.all()

    return render(request, 'pontos/inicio.html', {
        'pontos': pontos
    })


def residuos_permitidos(request):
    residuos = Residuo.objects.order_by('nome')

    return render(request, 'pontos/residuos_permitidos.html', {
        'residuos': residuos
    })


def denuncia(request):
    return render(request, 'pontos/denuncia.html')


def formatar_numero_br(valor, casas_decimais=None):
    if casas_decimais is None:
        casas_decimais = 0 if float(valor).is_integer() else 2
    formatado = f'{valor:,.{casas_decimais}f}'
    return formatado.replace(',', '\0').replace('.', ',').replace('\0', '.')


def preparar_barras_horizontais(itens):
    maior_valor = max(item['value'] for item in itens)
    for item in itens:
        item['display_value'] = formatar_numero_br(item['value'])
        item['bar_width'] = max(1, item['value'] / maior_valor * 100)


def analytics(request):
    arquivo_dados = (
        Path(__file__).parent
        / 'static'
        / 'pontos'
        / 'data'
        / 'spregula_analytics.json'
    )
    with arquivo_dados.open(encoding='utf-8') as arquivo:
        dados = json.load(arquivo)

    for grafico in dados['charts']:
        if grafico['kind'] == 'bar':
            maior_valor = max(item['value'] for item in grafico['series'])
            for item in grafico['series']:
                item['display_value'] = formatar_numero_br(
                    item['value'], grafico.get('decimal_places')
                )
                item['bar_height'] = max(
                    8, item['value'] / maior_valor * 180
                )
        elif grafico['kind'] in {'overview', 'horizontal'}:
            preparar_barras_horizontais(grafico['metrics'])
        elif grafico['kind'] == 'metric_groups':
            for grupo in grafico['metric_groups']:
                preparar_barras_horizontais(grupo['metrics'])
            for item in grafico['impact_metrics']:
                item['display_value'] = formatar_numero_br(item['value'])
            grafico['display_total_vehicles'] = formatar_numero_br(
                grafico['total_vehicles']
            )
        else:
            for item in grafico['metrics']:
                item['display_value'] = formatar_numero_br(item['value'])

        if 'total' in grafico:
            grafico['display_total'] = formatar_numero_br(grafico['total'])

    return render(request, 'pontos/analytics.html', {'dados': dados})


def detalhes(request, id):
    ponto = get_object_or_404(PontoColeta, id=id)

    return render(request, 'pontos/detalhes.html', {
        'ponto': ponto
    })


def buscar(request):
    termo = request.GET.get('q', '').strip()

    if termo:
        filtro = Q(residuos_aceitos__nome__icontains=termo)
        if normalizar_termo(termo) in MATERIAIS_RECICLAVEIS:
            filtro |= Q(residuos_aceitos__nome__iexact='Recicláveis')
        pontos = PontoColeta.objects.filter(filtro).distinct()
    else:
        pontos = PontoColeta.objects.all()

    return render(request, 'pontos/busca.html', {
        'pontos': pontos,
        'termo': termo
    })