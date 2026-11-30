from unittest.mock import Mock, patch

from django.test import TestCase
from requests import Timeout


class BuscarCepTests(TestCase):
    @patch('integracao.views.requests.get')
    def test_retorna_campos_filtrados(self, mock_get):
        resposta = Mock()
        resposta.status_code = 200
        resposta.json.return_value = {
            'cep': '01001-000', 'logradouro': 'Praça da Sé', 'bairro': 'Sé',
            'localidade': 'São Paulo', 'uf': 'SP', 'ibge': '3550308'
        }
        mock_get.return_value = resposta

        response = self.client.get('/api/consulta-cep/01001000/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['cidade'], 'São Paulo')
        self.assertNotIn('ibge', response.json())
        mock_get.assert_called_once_with('https://viacep.com.br/ws/01001000/json/', timeout=5)

    def test_rejeita_cep_com_tamanho_invalido(self):
        response = self.client.get('/api/consulta-cep/1234/')
        self.assertEqual(response.status_code, 400)

    @patch('integracao.views.requests.get')
    def test_retorna_404_quando_cep_nao_existe(self, mock_get):
        resposta = Mock()
        resposta.status_code = 200
        resposta.json.return_value = {'erro': True}
        mock_get.return_value = resposta

        response = self.client.get('/api/consulta-cep/99999999/')
        self.assertEqual(response.status_code, 404)

    @patch('integracao.views.requests.get', side_effect=Timeout)
    def test_retorna_502_quando_viacep_falha(self, mock_get):
        response = self.client.get('/api/consulta-cep/01001000/')
        self.assertEqual(response.status_code, 502)
