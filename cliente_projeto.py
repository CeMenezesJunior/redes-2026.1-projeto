import socket

proxy_host = "127.0.0.1"
proxy_port = 8080

requisicao = (
    "GET http://viacep.com.br/ws/01001000/json/ HTTP/1.1\r\n"
    "Host: viacep.com.br\r\n"
    "Connection: close\r\n"
    "\r\n"
)

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.connect((proxy_host, proxy_port))
cliente.sendall(requisicao.encode())

resposta = b""
while True:
    dados = cliente.recv(4096)
    if not dados:
        break
    resposta += dados

cliente.close()

print(resposta.decode(errors="ignore"))