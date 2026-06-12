import json
import urllib.request

dados = {
    "id_estacao": 1,
    "status": "carregando"
}

json_dados = json.dumps(dados).encode()

requisicao = urllib.request.Request(
    "http://localhost:8001",
    data=json_dados,
    headers={"Content-Type": "application/json"}
)

try:
    resposta = urllib.request.urlopen(requisicao)

    print("HTTP:", resposta.status)
    print(resposta.read().decode())

except Exception as erro:
    print(erro)