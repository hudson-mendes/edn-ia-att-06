"""Crie um programa que realize consultas a cotações de moedas em 
relação ao Real (BRL) usando a API AwesomeAPI, mostre valor atual, 
máxima, mínima e data/hora da última atualização, caso a moeda não 
existir ou houver erro na requisição, retorne uma mensagem de erro."""


import requests
from datetime import datetime

def consultar_cotacao_moeda(moeda):
    url = f'https://economia.awesomeapi.com.br/json/last/{moeda}-BRL'
    resposta = requests.get(url)
    if resposta.status_code == 200:
        dados = resposta.json()
        chave = f'{moeda}BRL'
        if chave in dados:
            cotacao = dados[chave]
            valor_atual = cotacao['bid']
            valor_maximo = cotacao['high']
            valor_minimo = cotacao['low']
            data_hora = datetime.fromtimestamp(int(cotacao['timestamp'])).strftime('%Y-%m-%d %H:%M:%S')
            return valor_atual, valor_maximo, valor_minimo, data_hora
        else:
            return None
    else:
        return None
moeda_input = input("Informe a sigla da moeda (ex: USD, EUR, GBP): ").upper()
resultado = consultar_cotacao_moeda(moeda_input)
if resultado:
    valor_atual, valor_maximo, valor_minimo, data_hora = resultado
    print(f"Cotação da moeda {moeda_input} em relação ao BRL:")
    print("Valor Atual:", valor_atual)
    print("Valor Máximo:", valor_maximo)
    print("Valor Mínimo:", valor_minimo)
    print("Data/Hora da Última Atualização:", data_hora)
else:
    print("Falha na consulta. Verifique a sigla da moeda informada.")
