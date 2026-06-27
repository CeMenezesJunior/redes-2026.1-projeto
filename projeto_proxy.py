import socket
import threading
import select
import time

BUFFER = 4096

def tunelar(cliente, servidor, host_destino):
    sockets = [cliente, servidor]
    bytes_c2s = 0
    bytes_s2c = 0
    inicio = time.time()

    while True:
        prontos, _, _ = select.select(sockets, [], [], 10)

        if not prontos:
            break

        for sock in prontos:
            dados = sock.recv(BUFFER)
            if not dados:
                fim = time.time()
                print(f"[HTTPS] Conexão encerrada com {host_destino}")
                print(f"[HTTPS] Cliente -> Servidor: {bytes_c2s} bytes")
                print(f"[HTTPS] Servidor -> Cliente: {bytes_s2c} bytes")
                print(f"[HTTPS] Duração: {(fim - inicio):.2f}s")
                return

            if sock is cliente:
                servidor.sendall(dados)
                bytes_c2s += len(dados)
            else:
                cliente.sendall(dados)
                bytes_s2c += len(dados)

def tratar_cliente(cliente_socket):
    try:
        requisicao = cliente_socket.recv(BUFFER)
        if not requisicao:
            cliente_socket.close()
            return

        texto = requisicao.decode(errors="ignore")
        primeira_linha = texto.split("\r\n")[0]

        if primeira_linha.startswith("CONNECT"):
            destino = primeira_linha.split()[1]
            host, porta = destino.split(":")
            porta = int(porta)

            print(f"[HTTPS] CONNECT para {host}:{porta}")

            servidor_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            inicio = time.time()
            servidor_socket.connect((host, porta))
            tempo_conexao = (time.time() - inicio) * 1000

            cliente_socket.sendall(b"HTTP/1.1 200 Connection Established\r\n\r\n")
            print(f"[HTTPS] Túnel criado em {tempo_conexao:.2f} ms")

            tunelar(cliente_socket, servidor_socket, f"{host}:{porta}")

            servidor_socket.close()
            cliente_socket.close()
            return

        else:
            print(f"[HTTP] Requisição recebida: {primeira_linha}")
            cliente_socket.close()

    except Exception as e:
        print(f"[ERRO] {e}")
        cliente_socket.close()

def iniciar_proxy(host="127.0.0.1", porta=8080):
    proxy = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    proxy.bind((host, porta))
    proxy.listen(5)

    print(f"Proxy escutando em {host}:{porta}")

    while True:
        cliente_socket, addr = proxy.accept()
        print(f"[CONEXÃO] Cliente conectado: {addr}")
        thread = threading.Thread(target=tratar_cliente, args=(cliente_socket,))
        thread.start()


iniciar_proxy()