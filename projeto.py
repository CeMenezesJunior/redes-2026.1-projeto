import socket
import threading
import time

BUFFER = 4096

def tratar_cliente(cliente_socket):
    try:
        requisicao = cliente_socket.recv(BUFFER)
        if not requisicao:
            cliente_socket.close()
            return

        texto = requisicao.decode(errors="ignore")
        linhas = texto.split("\r\n")
        primeira_linha = linhas[0]

        host = None
        for linha in linhas:
            if linha.lower().startswith("host:"):
                host = linha.split(":", 1)[1].strip()
                break

        if not host:
            cliente_socket.close()
            return

        print(f"\n[PROXY] Requisição recebida: {primeira_linha}")
        print(f"[PROXY] Host destino: {host}")

        servidor_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        servidor_socket.connect((host, 80))

        inicio = time.time()
        servidor_socket.sendall(requisicao)

        resposta_completa = b""
        while True:
            dados = servidor_socket.recv(BUFFER)
            if not dados:
                break
            resposta_completa += dados
            cliente_socket.sendall(dados)

        fim = time.time()

        tamanho = len(resposta_completa)
        tempo_ms = (fim - inicio) * 1000

        status_line = resposta_completa.split(b"\r\n", 1)[0].decode(errors="ignore")

        print(f"[PROXY] Status: {status_line}")
        print(f"[PROXY] Tempo de resposta: {tempo_ms:.2f} ms")
        print(f"[PROXY] Tamanho da resposta: {tamanho} bytes")

        servidor_socket.close()
        cliente_socket.close()

    except Exception as e:
        print(f"[ERRO] {e}")
        cliente_socket.close()

def iniciar_proxy(host="127.0.0.1", porta=8080):
    proxy = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    proxy.bind((host, porta))
    proxy.listen(5)

    print(f"Proxy HTTP escutando em {host}:{porta}")

    while True:
        cliente_socket, addr = proxy.accept()
        print(f"\n[CONEXÃO] Cliente conectado: {addr}")

        thread = threading.Thread(target=tratar_cliente, args=(cliente_socket,))
        thread.start()


iniciar_proxy()