import socket
import ssl

proxy_host = "127.0.0.1"
proxy_porta = 8080

porta_destino = 443

def conexao_proxy():
    try:
        cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        cliente.connect((proxy_host, proxy_porta))
        return cliente
    except Exception as e:
        print(f"Erro ao conectar ao proxy: {e}")
        return None
    
def conexao_host(host,cliente):
    try:
        connect_request = (
            f"CONNECT {host}:{porta_destino} HTTP/1.1\r\n"
            f"Host: {host}:{porta_destino}\r\n"
            f"Connection: keep-alive\r\n"
            f"\r\n"
        )

        cliente.sendall(connect_request.encode())

        resposta_proxy = cliente.recv(4096)
        print("Resposta do proxy ao CONNECT:")
        print(resposta_proxy.decode(errors="ignore"))

        if b"200 Connection Established" not in resposta_proxy:
            print("Proxy não abriu o túnel HTTPS.")
            cliente.close()
            exit()

    except Exception as e:
        print(f"Erro na conexão com o host: {e}")
        cliente.close()

def chamada_get_api(host,path,cliente):
    try:
        contexto_ssl = ssl.create_default_context()
        cliente_tls = contexto_ssl.wrap_socket(cliente, server_hostname=host)

        requisicao_https = (
            f"GET /{path} HTTP/1.1\r\n"
            f"Host: {host}\r\n"
            "Connection: close\r\n"
            "\r\n"
        )

        cliente_tls.sendall(requisicao_https.encode())

        resposta = b""
        while True:
            dados = cliente_tls.recv(4096)
            if not dados:
                break
            resposta += dados

        cliente_tls.close()

        print("\nResposta HTTPS:")
        print(resposta.decode(errors="ignore"))
    except Exception as e:
        print(f"Erro na chamada HTTPS: {e}")
        cliente.close()


def main():
    cliente = conexao_proxy()
    if not cliente:
        return
    url = input('Digite a url para fazer o get: \n')
    if not url:
        print("URL inválida.")
        cliente.close()
        return

    if '/' in url:
        host, path = url.split('/', 1)
    else:
        host = url
        path = ''
    
    conexao_host(host, cliente)
    chamada_get_api(host, path, cliente)

    cliente.close()


main()