import requests 

url = "https://economia.awesomeapi.com.br/last/USD-BRL"
resposta = requests.get(url)

dados = resposta.json()

valor = dados["USDBRL"]["bid"]
numero = float(valor)
print(numero)