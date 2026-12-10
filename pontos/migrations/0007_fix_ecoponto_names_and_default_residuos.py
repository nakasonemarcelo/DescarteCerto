import re

from django.db import migrations


ALIAS_MAP = {
    'Entulhos de construção civil': 'Entulhos para construção civil',
    'Entulhos encasados': 'Entulhos ensacados',
    'Podas de árvores domiciliares': 'Podas de árvores',
}

CANONICAL_RESIDUOS = [
    'Entulhos para construção civil',
    'Entulhos ensacados',
    'Móveis velhos',
    'Podas de árvores',
    'Recicláveis',
    'Colchões',
]


def normalize_ecoponto_title(nome):
    titulo = (nome or '').strip()
    if not titulo:
        return 'ECOPONTO'
    titulo = re.sub(r'^(?:ECOPONTO\s*[:\-]?\s*)', '', titulo, flags=re.IGNORECASE)
    titulo = re.sub(r'^(?:ECOPONTO\s+)', '', titulo, flags=re.IGNORECASE)
    titulo = re.sub(r'^(?:ECOPONTO\s*[:\-]?\s*)', '', titulo, flags=re.IGNORECASE)
    titulo = re.sub(r'^(?:Ecoponto\s*[:\-]?\s*)', '', titulo, flags=re.IGNORECASE)
    return f'ECOPONTO {titulo.strip()}'


def merge_duplicate_residuos(apps, schema_editor):
    Residuo = apps.get_model('residuos', 'Residuo')
    PontoColeta = apps.get_model('pontos', 'PontoColeta')

    for old_name, new_name in ALIAS_MAP.items():
        for residuo in list(Residuo.objects.filter(nome=old_name)):
            residuo.nome = new_name
            residuo.save(update_fields=['nome'])

    for nome in CANONICAL_RESIDUOS:
        residuos = list(Residuo.objects.filter(nome=nome).order_by('id'))
        if not residuos:
            Residuo.objects.create(nome=nome, descricao='', orientacao_descarte='')
            continue

        keep = residuos[0]
        for dup in residuos[1:]:
            for ponto in PontoColeta.objects.filter(residuos_aceitos=dup):
                ponto.residuos_aceitos.remove(dup)
                ponto.residuos_aceitos.add(keep)
            dup.delete()

    for ponto in PontoColeta.objects.all():
        ponto.nome = normalize_ecoponto_title(ponto.nome)
        ponto.save(update_fields=['nome'])

        residuos = list(ponto.residuos_aceitos.all())
        ponto.residuos_aceitos.set([])
        for nome in CANONICAL_RESIDUOS:
            residuo = Residuo.objects.filter(nome=nome).first()
            if residuo:
                ponto.residuos_aceitos.add(residuo)


class Migration(migrations.Migration):

    dependencies = [
        ('pontos', '0006_update_ecoponto_titles_and_default_residuos'),
        ('residuos', '0002_populate_residuos'),
    ]

    operations = [
        migrations.RunPython(merge_duplicate_residuos, migrations.RunPython.noop),
    ]
