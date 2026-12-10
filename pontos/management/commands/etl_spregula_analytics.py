import json
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import URLError
from urllib.parse import urljoin
from urllib.request import Request, urlopen

from django.core.management.base import BaseCommand, CommandError

from pontos.spregula_analytics import CHARTS, SOURCE_URL


class SpRegulaPageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.assets = {}
        self.page_date = []
        self._current_asset_id = None
        self._reading_date = False

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == 'picture':
            self._current_asset_id = attributes.get('data-fileentryid')
        elif tag == 'div' and 'psp-agencies-content__date' in attributes.get(
            'class', ''
        ).split():
            self._reading_date = True
        elif tag == 'img' and self._current_asset_id:
            self.assets[self._current_asset_id] = attributes.get('src', '')

    def handle_endtag(self, tag):
        if tag == 'picture':
            self._current_asset_id = None
        elif tag == 'div' and self._reading_date:
            self._reading_date = False

    def handle_data(self, data):
        if self._reading_date:
            self.page_date.append(data.strip())


class Command(BaseCommand):
    help = 'Extrai os indicadores publicados pela SP Regula para o painel Analytics.'

    def handle(self, *args, **options):
        request = Request(
            SOURCE_URL,
            headers={'User-Agent': 'DescarteCertoAnalytics/1.0'},
        )
        try:
            with urlopen(request, timeout=30) as response:
                page_html = response.read().decode('utf-8')
        except (URLError, TimeoutError, UnicodeDecodeError) as error:
            raise CommandError(
                f'Não foi possível extrair a página da SP Regula: {error}'
            ) from error

        parser = SpRegulaPageParser()
        parser.feed(page_html)

        missing_assets = [
            chart['source_asset_id']
            for chart in CHARTS
            if not parser.assets.get(chart['source_asset_id'])
        ]
        if missing_assets:
            raise CommandError(
                'A página da SP Regula não contém todos os infográficos '
                f'esperados. IDs ausentes: {", ".join(missing_assets)}'
            )

        charts = []
        for chart in CHARTS:
            transformed_chart = dict(chart)
            transformed_chart['source_image_url'] = urljoin(
                SOURCE_URL, parser.assets[chart['source_asset_id']]
            )
            charts.append(transformed_chart)

        dataset = {
            'source_url': SOURCE_URL,
            'source_date': ' '.join(filter(None, parser.page_date)),
            'extracted_at': datetime.now(timezone.utc).isoformat(timespec='seconds'),
            'charts': charts,
        }
        output_file = (
            Path(__file__).resolve().parents[2]
            / 'static'
            / 'pontos'
            / 'data'
            / 'spregula_analytics.json'
        )
        output_file.parent.mkdir(parents=True, exist_ok=True)
        output_file.write_text(
            json.dumps(dataset, ensure_ascii=False, indent=2) + '\n',
            encoding='utf-8',
        )

        self.stdout.write(
            self.style.SUCCESS(
                f'ETL concluído: {len(charts)} infográficos importados para '
                f'{output_file}.'
            )
        )
