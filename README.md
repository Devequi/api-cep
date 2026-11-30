# API de Consulta de CEP

API intermediária desenvolvida com Django REST Framework para consultar o serviço público ViaCEP, validar o CEP e retornar somente os campos necessários.

## Tecnologias

- Python 3.10+
- Django
- Django REST Framework
- Requests
- SQLite (banco padrão do Django)

## Como executar no Windows

```powershell
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Endpoint

`GET /api/consulta-cep/<cep>/`

Exemplo: `http://127.0.0.1:8000/api/consulta-cep/01001000/`

Resposta de sucesso:

```json
{
  "mensagem": "Dados consumidos com sucesso pela nossa API!",
  "endereco": "Praça da Sé",
  "bairro": "Sé",
  "cidade": "São Paulo",
  "estado": "SP"
}
```

O retorno é intencionalmente filtrado: campos do ViaCEP que não fazem parte do contrato desta API, como `ibge`, `gia`, `ddd` e `siafi`, não são repassados.

## Respostas de erro

- `400`: CEP inválido (deve conter exatamente 8 dígitos).
- `404`: CEP não encontrado pelo ViaCEP.
- `502`: falha ou resposta inesperada do serviço externo.

## Testar no navegador

Com o servidor em execução, acesse `http://127.0.0.1:8000/api/consulta-cep/01001000/`. O DRF disponibiliza a Browsable API, permitindo visualizar e testar a resposta.

## Fluxo da aplicação

1. O cliente faz uma requisição GET para a rota Django.
2. A URL encaminha o CEP para a view `buscar_cep`.
3. A view valida o formato e consulta o ViaCEP com `requests`.
4. A aplicação trata erros e seleciona apenas os campos definidos.
5. O DRF serializa e devolve a resposta JSON ao cliente.

## Por que criar uma API intermediária?

Sistemas corporativos frequentemente usam APIs internas como camada de integração. Essa camada desacopla o front-end dos fornecedores externos, padroniza respostas, aplica validações e regras de negócio, oculta campos desnecessários e centraliza o tratamento de falhas. Assim, o aplicativo consumidor depende do contrato da API interna, e não diretamente do formato ou comportamento de cada serviço externo.
