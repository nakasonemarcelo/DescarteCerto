from django.test import TestCase
from django.urls import reverse

from pontos.models import PontoColeta
from residuos.models import Residuo


class BuscaMateriaisReciclaveisTests(TestCase):
    def setUp(self):
        reciclaveis = Residuo.objects.get(nome='Recicláveis')
        outros_residuos = Residuo.objects.get(nome='Móveis velhos')

        self.ponto_reciclavel = PontoColeta.objects.create(
            nome='Ponto reciclável de teste',
            endereco='Rua de teste',
            horario_funcionamento='24 horas',
        )
        self.ponto_reciclavel.residuos_aceitos.add(reciclaveis)

        self.ponto_nao_reciclavel = PontoColeta.objects.create(
            nome='Ponto não reciclável de teste',
            endereco='Rua de teste',
            horario_funcionamento='24 horas',
        )
        self.ponto_nao_reciclavel.residuos_aceitos.add(outros_residuos)

        self.ponto_sem_residuos = PontoColeta.objects.create(
            nome='Ponto sem resíduos de teste',
            endereco='Rua de teste',
            horario_funcionamento='24 horas',
        )

    def test_each_recyclable_material_finds_points_accepting_recyclables(self):
        materiais = (
            'papel',
            'papelão',
            'plástico',
            'vidro',
            'alumínio',
            'cobre',
            'latão',
            'ferro',
            'zinco',
            'prata',
            'ouro',
        )

        for material in materiais:
            with self.subTest(material=material):
                response = self.client.get(reverse('buscar'), {'q': material})

                self.assertEqual(response.status_code, 200)
                self.assertIn(self.ponto_reciclavel, response.context['pontos'])
                self.assertNotIn(self.ponto_nao_reciclavel, response.context['pontos'])

    def test_material_search_ignores_accents_and_case(self):
        response = self.client.get(reverse('buscar'), {'q': 'PAPELAO'})

        self.assertIn(self.ponto_reciclavel, response.context['pontos'])

    def test_other_residue_search_keeps_existing_behavior(self):
        response = self.client.get(reverse('buscar'), {'q': 'Móveis'})

        self.assertIn(self.ponto_nao_reciclavel, response.context['pontos'])

    def test_search_page_keeps_the_filter_and_provides_a_clear_action(self):
        response = self.client.get(reverse('buscar'), {'q': 'cobre'})

        self.assertContains(response, f'action="{reverse("buscar")}"')
        self.assertContains(response, 'value="cobre"')
        self.assertContains(response, f'href="{reverse("buscar")}">Limpar</a>')

    def test_empty_filter_shows_all_points(self):
        response = self.client.get(reverse('buscar'))

        self.assertEqual(response.context['termo'], '')
        for ponto in (
            self.ponto_reciclavel,
            self.ponto_nao_reciclavel,
            self.ponto_sem_residuos,
        ):
            self.assertIn(ponto, response.context['pontos'])


class AnalyticsTests(TestCase):
    def test_dashboard_renders_all_seven_source_graphics(self):
        response = self.client.get(reverse('analytics'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Analytics de resíduos sólidos')
        self.assertContains(response, 'Coleta no primeiro semestre de 2026')
        self.assertContains(response, 'Coleta domiciliar comum')
        self.assertContains(response, 'Coleta seletiva')
        self.assertContains(response, 'Coleta de resíduos de saúde')
        self.assertContains(response, 'Coleta da Operação Centro')
        self.assertContains(response, 'Veículos e profissionais na coleta')
        self.assertContains(response, 'Educação ambiental')
        self.assertEqual(len(response.context['dados']['charts']), 7)
        self.assertContains(response, 'analytics-horizontal-bar')
        self.assertContains(response, 'Equipe de coleta')
        self.assertContains(response, 'Economia de diesel')
        self.assertEqual(
            response.context['dados']['charts'][0]['metrics'][0]['bar_width'],
            100,
        )

    def test_dashboard_includes_source_and_localized_chart_values(self):
        response = self.client.get(reverse('analytics'))

        self.assertContains(response, 'SP Regula — Quantitativos')
        self.assertContains(response, '3.452.796,87')
        self.assertContains(response, '656.738')
