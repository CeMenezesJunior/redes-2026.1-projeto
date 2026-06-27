# redes-2026.1-projeto
Projeto final da Disciplina de Redes 2026.1

Objetivo do projeto: Fazer chamadas API passando por um proxy usando uma conexão HTTPS que fica escutando tudo o tempo inteiro 

São 2 arquivos em python
- cliente_projeto.py
  - Função: fazer as chamadas para as API pelo proxy, lado do usuário 
  - Importa duas bibliotecas socket e ssl (suas funções serão explicadas no decorrer do código)
  - São setados valores de host e porta para o Proxy que são os mesmo estabelecidos no arquivo do listener
  - Com isso foi criada uma função conexao_proxy que recebe a variável url como padrão
    - Com isso é iniciado um try-exception para estabelecimento de conexão com o Proxy
      - É criado um socket para o que seja feito o estabelecimento de conexão e o retorno desse socket é armazenado em uma variável
      - É feita a conexão com o proxy, se der errado estoura uma exception
      - É retornado os valores do socket
  - A função de conexão com host que recebe o valor do host e o valor do socket
    - Também sendo estabelecido um try-exception para ser feita a conexão 
    - É criado uma variável de request de conexão para o HTTPS passando o host e a porta_destino que já estão setadas nesse momento
    - É feita envio para o proxy do request de conexão conexão com o host
    - Caso a conexão com o host seja estabelecida, ou seja o túnel HTTPS foi aberto, é escrito na tela que a conexão foi estabelecida 
    - Caso contrário a conexão é desativada e é feito o encerramento do processo
  - A função de chamada_get_api que recebe os valores de host, path e socket 
    - É usada a biblioteca ssl para a criação de um contexto TLS com o objetivo de criar conexão segura para o cliente, incluindo verificação de certificados e escolha automática de protocolos e cifras mais modernas.
    - É preparada a requisição do tipo get para que sejam retornados os dados que são chamados pela API recebendo as variáveis de path e host
    - A partir da conexão tls é feito o request de get para o host
    - É feito um aguardo da resposta do get e depois é fechada a conexão com o tls
    - É escrito o resultado na tela do usuário
  - Função main que gere todas as chamadas e funções além de separar a url de forma que crie o host e o path 
- projeto_proxy.py
  - Função: executar um proxy em listener para fazer as conexões com os servidores usando sockets
  - Importa quatro bibliotecas socket, threading, select e time que serão explicadas no decorrer do código
  - o valor de Buffer é definido com 4096
  - É criada a função tunelar que tem o objetivo de fazer o túnel para a conexão HTTPS recebendo o socket, servidor e o host do destino 
    - É estabelecido uma variável sockets com as variáveis cliente(socket) e servidor, além dela é estabelecido a varável bytes_c2s e bytes_s2c = 0 e um timer é iniciado
    - É feita uma verificação se ou o lado do cliente ou o lado do servidor deu uma resposta 
    - No momento em que a resposta é dada esse dado é exibido na tela mostrando que o túnel HTTPS foi estabelecido usando as variáveis bytes para mostrar a quantidade de bytes que foram usadas nas conexões cliente -> servidor e na servidor -> cliente 
  - A função tratar_cliente recebe a variável cliente_socket
    - É iniciado um try-exception com o objetivo de estabelecer as conexões do cliente
      - é criada uma variável requisição com o valor de retorno do socket do cliente dentro do Buffer, se o valor não houver um retorno valido é fechada a conexão
      - É capturada a primeira linha do request para verificação se está escrita no formato correto
      - São feitas atribuições com objetivo de acertar o host e a porta de destino
      - É feita uma conexão ao socket de destino com o objetivo de ver se o destino está pronto para receber conexão
      - Se a resposta for positiva é estabelecido um túnel de conexão com o servidor de destino onde pode ser feita as chamadas get
      - Caso contrário a chamada é abortada 
  - A função iniciar_proxy tem como objetivo ativar o listener no host e porta do proxy
    - É feita o listener no host e porta
    - Fica aguardando conexão e lançando threads para controlar os envios para o sistema



Lista de links:
parallelum.com.br/fipe/api/v1/carros/marcas
api.chucknorris.io/jokes/random
api.adviceslip.com/advice
viacep.com.br/ws/01001000/json/