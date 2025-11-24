"""Desenvolva um programa que consulte informações de
endereço a partir de um CEP fornecido pelo usuário,
utilizando a API ViaCEP. O programa deve exibir o
logradouro, bairro, cidade e estado correspondentes ao CEP
consultado. Caso o CEP não existir ou houver erro na 
requisição, mostre uma mensagem de falha."""


import requests

def consultar_cep(cep):
    url = f'https://viacep.com.br/ws/{cep}/json/'
    resposta = requests.get(url)
    if resposta.status_code == 200:
        dados = resposta.json()
        if 'erro' not in dados:
            logradouro = dados.get('logradouro', 'N/A')
            bairro = dados.get('bairro', 'N/A')
            cidade = dados.get('localidade', 'N/A')
            estado = dados.get('uf', 'N/A')
            return logradouro, bairro, cidade, estado
        else:
            return None
    else:
        return None
cep_input = input("Informe o CEP para consulta (somente números): ")
resultado = consultar_cep(cep_input)
if resultado:
    logradouro, bairro, cidade, estado = resultado
    print("Logradouro:", logradouro)
    print("Bairro:", bairro)
    print("Cidade:", cidade)
    print("Estado:", estado)
else:
    print("Falha na consulta. Verifique o CEP informado.")
