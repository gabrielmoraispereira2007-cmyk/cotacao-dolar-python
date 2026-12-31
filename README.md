# Monitoramento de Cotação do Dólar (USD/BRL) em Python

Projeto prático desenvolvido em Python puro para consultar a cotação atual do dólar via REST API, exibir alertas automáticos no terminal e salvar o histórico de registros em um arquivo CSV.

## Funcionalidades
- Consumo da **AwesomeAPI** (`USD-BRL`) via requisição HTTP GET.
- Leitura de JSON aninhado e conversão da cotação para número decimal (`float`).
- Alerta condicional (`if / else`) quando o dólar atinge ou ultrapassa o valor-alvo.
- Registro automático de data e hora (`datetime`) de cada consulta.
- Persistência do histórico em arquivo `historico_dolar.csv` no modo *append* (`"a"`).
- Tratamento de erros com `try / except` e `raise_for_status()` para evitar travamentos em falhas de rede ou API.

## Tecnologias Utilizadas
- Python 3
- `requests` (consumo de API)
- `datetime` (data e hora — biblioteca nativa)
- `csv` (gravação do histórico — biblioteca nativa)

## Como Executar o Projeto
1. Clone o repositório:
   ```bash
   git clone [https://github.com/gabrielmoraispereira2007-cmyk/cotacao-dolar-python.git](https://github.com/gabrielmoraispereira2007-cmyk/cotacao-dolar-python.git)