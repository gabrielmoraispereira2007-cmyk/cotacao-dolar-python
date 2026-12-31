import requests 

url = "https://economia.awesomeapi.com.br/last/USD-BRL"
resposta = requests.get(url)

dados = resposta.json()

valor = dados["USDBRL"]["bid"]
numero = float(valor)
print(numero)

if numero >= 5.50:
    print("Alerta: O Dólar está alto!!")
else:
    print("Tudo certo: Valor dentro do esperado \nDólar em um bom momento para compra!") 