from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class Servidor(BaseHTTPRequestHandler):

    def do_POST(self):
        try:
            tamanho = int(self.headers['Content-Length'])
            dados = self.rfile.read(tamanho)

            conteudo = json.loads(dados)

            if "temperatura" not in conteudo or "status" not in conteudo:
                raise ValueError("Campos ausentes")

            temperatura = conteudo["temperatura"]
            status = conteudo["status"]

            if temperatura > 70 or status == "manutencao":
                resposta = {"bloquear": True}
            else:
                resposta = {"bloquear": False}

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()

            self.wfile.write(json.dumps(resposta).encode())

        except:
            self.send_response(400)
            self.end_headers()
            self.wfile.write(b"Erro no JSON")

servidor = HTTPServer(("localhost", 8001), Servidor)

print("Servidor iniciado na porta 8001")
servidor.serve_forever()