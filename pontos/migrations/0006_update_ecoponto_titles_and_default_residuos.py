from django.db import migrations


DEFAULT_RESIDUOS = [
    'Entulhos para construção civil',
    'Entulhos ensacados',
    'Móveis velhos',
    'Podas de árvores',
    'Recicláveis',
    'Colchões',
]


def normalize_ecoponto_name(nome):
    nome = (nome or '').strip()
    if not nome:
        return 'ECOPONTO'
    if nome.upper().startswith('ECOPONTO'):
        return nome
    return f'ECOPONTO: {nome.replace("Ecoponto: ", "").replace("Ecoponto ", "").replace("Ecoponto", "").strip()}'


def update_ecopontos_and_residuos(apps, schema_editor):
    PontoColeta = apps.get_model('pontos', 'PontoColeta')
    Residuo = apps.get_model('residuos', 'Residuo')

    residuos_map = {}
    for nome in DEFAULT_RESIDUOS:
        residuo, _ = Residuo.objects.get_or_create(nome=nome)
        residuos_map[nome] = residuo

    for residuo in Residuo.objects.filter(nome__in=['Entulhos de construção civil', 'Entulhos encasados', 'Podas de árvores domiciliares']):
        if residuo.nome == 'Entulhos de construção civil':
            residuo.nome = 'Entulhos para construção civil'
            residuo.save(update_fields=['nome'])
        elif residuo.nome == 'Entulhos encasados':
            residuo.nome = 'Entulhos ensacados'
            residuo.save(update_fields=['nome'])
        elif residuo.nome == 'Podas de árvores domiciliares':
            residuo.nome = 'Podas de árvores'
            residuo.save(update_fields=['nome'])

    for ponto in PontoColeta.objects.all():
        ponto.nome = normalize_ecoponto_name(ponto.nome)
        ponto.save(update_fields=['nome'])
        ponto.residuos_aceitos.set([])
        for nome in DEFAULT_RESIDUOS:
            ponto.residuos_aceitos.add(residuos_map[nome])


class Migration(migrations.Migration):

    dependencies = [
        ('pontos', '0005_populate_ecopontos'),
        ('residuos', '0002_populate_residuos'),
    ]

    operations = [
        migrations.RunPython(update_ecopontos_and_residuos, migrations.RunPython.noop),
    ]
