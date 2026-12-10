SOURCE_URL = (
    'https://prefeitura.sp.gov.br/web/spregula/w/residuos_solidos/menu/185375'
)

CHARTS = [
    {
        'source_asset_id': '62059684',
        'title': 'Coleta no primeiro semestre de 2026',
        'kind': 'overview',
        'period': 'Acumulado no 1º semestre de 2026',
        'color': '#1680bd',
        'total': 1922686,
        'unit': 'toneladas',
        'metrics': [
            {'label': 'Resíduos comuns', 'value': 1821462},
            {'label': 'Resíduos recicláveis', 'value': 48775},
            {'label': 'Resíduos de saúde', 'value': 24540},
            {'label': 'Operação Centro', 'value': 22499},
            {'label': 'Resíduos de vidro', 'value': 887},
            {'label': 'Resíduos têxteis', 'value': 4523},
        ],
    },
    {
        'source_asset_id': '62059701',
        'title': 'Coleta domiciliar comum',
        'kind': 'bar',
        'period': 'Toneladas; 2026 acumulado de janeiro a agosto',
        'color': '#1680bd',
        'trend': '+4,3% em relação ao mesmo período de 2025',
        'decimal_places': 2,
        'series': [
            {'label': '2023', 'value': 3452796.87},
            {'label': '2024', 'value': 3515494.76},
            {'label': '2025', 'value': 3549352.35},
            {'label': '2026 (jan–ago)', 'value': 2433274.03},
        ],
    },
    {
        'source_asset_id': '62059718',
        'title': 'Coleta seletiva',
        'kind': 'bar',
        'period': 'Toneladas; 2026 acumulado de janeiro a agosto',
        'color': '#4ba62f',
        'trend': '+4,3% em relação ao mesmo período de 2025',
        'decimal_places': 2,
        'series': [
            {'label': '2023', 'value': 72412.62},
            {'label': '2024', 'value': 92080.73},
            {'label': '2025', 'value': 93389.05},
            {'label': '2026 (jan–ago)', 'value': 65240.99},
        ],
    },
    {
        'source_asset_id': '62059735',
        'title': 'Coleta de resíduos de saúde',
        'kind': 'bar',
        'period': 'Toneladas; 2026 acumulado de janeiro a agosto',
        'color': '#c40000',
        'trend': '+0,3% em relação ao mesmo período de 2025',
        'decimal_places': 2,
        'series': [
            {'label': '2023', 'value': 49207.06},
            {'label': '2024', 'value': 49581.54},
            {'label': '2025', 'value': 49813.01},
            {'label': '2026 (jan–ago)', 'value': 33276.48},
        ],
    },
    {
        'source_asset_id': '62059752',
        'title': 'Coleta da Operação Centro',
        'kind': 'bar',
        'period': 'Toneladas; 2026 acumulado de janeiro a agosto',
        'color': '#1680bd',
        'trend': '+25,7% em relação ao mesmo período de 2025',
        'decimal_places': 2,
        'series': [
            {'label': '2023', 'value': 21291.83},
            {'label': '2024', 'value': 37720.35},
            {'label': '2025', 'value': 36805.14},
            {'label': '2026 (jan–ago)', 'value': 30346.32},
        ],
    },
    {
        'source_asset_id': '62060069',
        'title': 'Veículos e profissionais na coleta',
        'kind': 'metric_groups',
        'period': 'Referência ao final do 1º semestre de 2026',
        'color': '#1680bd',
        'metric_groups': [
            {
                'title': 'Equipe de coleta',
                'unit': 'profissionais',
                'metrics': [
                    {'label': 'Coletores', 'value': 3697},
                    {'label': 'Motoristas', 'value': 1426},
                ],
            },
            {
                'title': 'Frota por tipo de combustível',
                'unit': 'veículos',
                'metrics': [
                    {'label': 'Biometano', 'value': 221},
                    {'label': 'Elétricos', 'value': 42},
                    {'label': 'Diesel', 'value': 508},
                ],
            },
        ],
        'total_vehicles': 771,
        'impact_metrics': [
            {'label': 'Economia de diesel', 'value': 683598, 'unit': 'litros'},
            {'label': 'Economia de CO₂', 'value': 1846, 'unit': 'toneladas'},
            {
                'label': 'Árvores capturando CO₂',
                'value': 31377,
                'unit': 'árvores',
            },
        ],
    },
    {
        'source_asset_id': '62060086',
        'title': 'Educação ambiental',
        'kind': 'horizontal',
        'period': 'Acumulado no 1º semestre de 2026',
        'color': '#4ba62f',
        'comparison_note': (
            'Os indicadores contam atividades de naturezas diferentes; '
            'cada unidade está indicada e as barras mostram apenas a '
            'magnitude de cada valor.'
        ),
        'metrics': [
            {
                'label': 'Vias atendidas porta a porta',
                'value': 2069,
                'unit': 'vias',
            },
            {
                'label': 'Prédios públicos atendidos',
                'value': 480,
                'unit': 'prédios',
            },
            {
                'label': 'Unidades educacionais atendidas',
                'value': 1145,
                'unit': 'unidades',
            },
            {
                'label': 'Visitantes recebidos nas unidades',
                'value': 3418,
                'unit': 'visitantes',
            },
            {
                'label': 'Ações de educação ambiental',
                'value': 2595,
                'unit': 'ações',
            },
            {
                'label': 'Pessoas atendidas e/ou impactadas',
                'value': 656738,
                'unit': 'pessoas',
            },
        ],
    },
]
