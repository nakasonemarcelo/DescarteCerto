from django.db import migrations


def populate_residuos(apps, schema_editor):
    Residuo = apps.get_model('residuos', 'Residuo')

    residuos = [
        {
            'nome': 'Entulhos de construção civil',
            'descricao': 'Entulhos de pequenas reformas, sem estar encasados, até 1 m².',
            'orientacao_descarte': 'Separe o material em pequenos volumes e encaminhe para coleta de construção civil.',
        },
        {
            'nome': 'Entulhos encasados',
            'descricao': 'Entulhos encasados, até 15 sacos de 50 litros.',
            'orientacao_descarte': 'Acondicione os sacos em volume compatível com a coleta e evite misturar com resíduos orgânicos.',
        },
        {
            'nome': 'Móveis velhos',
            'descricao': 'Móveis velhos e restos de móveis em desuso.',
            'orientacao_descarte': 'Desmonte o item quando necessário e entregue em pontos de coleta específicos.',
        },
        {
            'nome': 'Podas de árvores domiciliares',
            'descricao': 'Galhos e resíduos de poda de árvores em áreas domésticas.',
            'orientacao_descarte': 'Acondicione os materiais em feixes ou sacos e encaminhe à coleta de resíduos verdes.',
        },
        {
            'nome': 'Recicláveis',
            'descricao': 'Papelão, plástico, vidro e metais.',
            'orientacao_descarte': 'Entregue em sacos transparentes para facilitar a separação e reciclagem.',
        },
        {
            'nome': 'Gesso',
            'descricao': 'Resíduos de gesso de construção e reforma.',
            'orientacao_descarte': 'Em alguns pontos, o gesso pode ser aceito em pequenas quantidades; verifique o local antes do descarte.',
        },
        {
            'nome': 'Colchões',
            'descricao': 'Colchões usados em desuso.',
            'orientacao_descarte': 'Entregue em pontos autorizados para reaproveitamento ou reciclagem do material.',
        },
        {
            'nome': 'Eletrodomésticos',
            'descricao': 'Eletrodomésticos usados e em fim de vida útil.',
            'orientacao_descarte': 'Evite descartar em lixo comum; encaminhe para coleta especializada.',
        },
        {
            'nome': 'Lixo domiciliar com resíduos orgânicos',
            'descricao': 'Resíduos domésticos que contêm matéria orgânica.',
            'orientacao_descarte': 'Não é aceito em pontos de coleta reciclável; sepere de acordo com a coleta regular.',
        },
        {
            'nome': 'Telhas de amianto',
            'descricao': 'Telhas de amianto em fase de descarte.',
            'orientacao_descarte': 'Este material exige manuseio especial e não deve ser descartado em coleta comum.',
        },
    ]

    for item in residuos:
        Residuo.objects.get_or_create(
            nome=item['nome'],
            defaults={
                'descricao': item['descricao'],
                'orientacao_descarte': item['orientacao_descarte'],
            },
        )


class Migration(migrations.Migration):

    dependencies = [
        ('residuos', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(populate_residuos, migrations.RunPython.noop),
    ]
