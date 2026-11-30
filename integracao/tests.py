from unittest.mock import Mock, patch
from django.test import SimpleTestCase
from requests import Timeout
from .views import buscar_cep


class BuscarCepTests(SimpleTestCase):
    @patch('integracao.views.requests.get')
    def test_retorna_campos_filtrados(self, mock_get):
        resposta = Mock()
        resposta.status_code = 200
        resposta.json.return_value = {
            'cep': '01001-000', 'logradouro': 'Praça da Sé', 'bairro': 'Sé',
            'localidade': 'São Paulo', 'uf': 'SP', 'ibge': '3550308'
        }
        mock_get.return_value = resposta
        response = buscar_cep.__wrapped__(None, '01001000')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['cidade'], 'São Paulo')
        self.assertNotIn('ibge', response.data)
        mock_get.assert_called_once_with('https://viacep.com.br/ws/01001000/json/', timeout=5)

    def test_rejeita_cep_com_tamanho_invalido(self):
        response = buscar_cep.__wrapped__(None, '1234')
        self.assertEqual(response.status_code, 400)

    @patch('integracao.views.requests.get')
    def test_retorna_404_quando_cep_nao_existe(self, mock_get):
        resposta = Mock()
        resposta.status_code = 200
        resposta.json.return_value = {'erro': True}
        mock_get.return_value = resposta
        response = buscar_cep.__wrapped__(None, '99999999')
        self.assertEqual(response.status_code, 404)

    @patch('integracao.views.requests.get', side_effect=Timeout)
    def test_retorna_502_quando_viacep_falha(self, mock_get):
        response = buscar_cep.__wrapped__(None, '01001000')
        self.assertEqual(response.status_code, 502)
