import re

import requests
from requests import RequestException
from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(['GET'])
def buscar_cep(request, cep):
    """Consulta o ViaCEP e devolve somente os campos previstos pela API."""
    cep_limpo = re.sub(r'\\D', '', cep)
    if len(cep_limpo) != 8:
        return Response({'erro': 'CEP inválido. Informe exatamente 8 dígitos.'}, status=400)

    url_viacep = f'https://viacep.com.br/ws/{cep_limpo}/json/'
    try:
        resposta_viacep = requests.get(url_viacep, timeout=5)
        resposta_viacep.raise_for_status()
        dados = resposta_viacep.json()
    except (RequestException, ValueError):
        return Response({'erro': 'Não foi possível consultar o serviço ViaCEP no momento.'}, status=502)

    if dados.get('erro'):
        return Response({'erro': 'CEP não encontrado.'}, status=404)

    return Response({
        'mensagem': 'Dados consumidos com sucesso pela nossa API!',
        'endereco': dados.get('logradouro', ''),
        'bairro': dados.get('bairro', ''),
        'cidade': dados.get('localidade', ''),
        'estado': dados.get('uf', ''),
    })
