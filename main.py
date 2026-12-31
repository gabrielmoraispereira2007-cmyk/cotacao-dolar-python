import requests 
from datetime import datetime
import csv 

url = "https://economia.awesomeapi.com.br/last/USD-BRL"
try: 
    resposta = requests.get(url)
    resposta.raise_for_status()

    dados = resposta.json()

    valor = dados["USDBRL"]["bid"]
    numero = float(valor)

    if numero >= 5.50:
        print("Alerta: O Dólar está alto!!")
    else:
        print("Tudo certo: Valor dentro do esperado \nDólar em um bom momento para compra!") 

    data_hora = datetime.now()
    data_formada = data_hora.strftime("%d/%m/%y %H:%M:%S")
    print(numero, data_formada)

    with open("historico_dolar.csv", mode="a", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow([data_formada, numero])

except Exception as erro: 
    print("Houve uma falha ao consultar a API")