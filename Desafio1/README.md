# README
Este README descreve a solução completa para criar dois containers que se comunicam por uma rede Docker customizada: um servidor web (Flask) expondo a porta 8080 e um cliente que realiza requisições HTTP periódicas usando curl. Inclui arquitetura, decisões técnicas, funcionamento detalhado e instruções passo a passo para subir e testar.
# Descrição da solução e arquitetura
A solução implementa dois microsserviços simples que comunicam via rede Docker nomeada:
- Servidor web (Flask): expõe um endpoint HTTP na porta 8080 e retorna uma mensagem indicando sucesso na comunicação.
- Cliente (curl): executa um loop infinito enviando requisições periódicas ao servidor usando o nome DNS do container.
# Decisões técnicas
- Flask no servidor: leve, fácil de configurar e suficiente para expor um endpoint HTTP.
- Alpine no cliente: imagem mínima com curl e bash para simplicidade e velocidade de build.
- Rede Docker nomeada: garante descoberta de serviço via DNS.
- Scripts de execução: automatizam criação de rede, build das imagens e execução dos containers.
- Logs de comunicação: demonstram requisições periódicas do cliente e respostas do servidor, atendendo aos critérios de avaliação.
# Funcionamento

## Containers e rede

### Container servidor:
-   Imagem baseada em python:3.9-slim.
-   Executa app.py ouvindo em 0.0.0.0:8080.
-   Exposição de porta interna 8080; pode ser publicada externamente com -p 8080:8080.
### Container cliente:
-   Imagem baseada em alpine.
-   Executa run.sh que:
-   Resolve o hostname server via DNS interno da rede Docker.
-   Faz curl para http://server:8080 a cada 5 segundos.
-   Imprime logs de requisição e resposta.
### Rede Docker:
-   Rede nomeada desafio1-net.
-   Ambos os containers são conectados a essa rede.
-   Comunicação ocorre por nomes de container (sem necessidade de IPs).

## Fluxo de mensagens
- Cliente inicia loop: “Enviando requisição para http://server:8080...”.
- Servidor recebe GET /, responde com texto “Olá, cliente! Comunicação estabelecida com sucesso”.
- Cliente imprime resposta e aguarda 5 segundos.
- Ciclo se repete continuamente, demonstrando comunicação estável.
## Pré-requisitos
- Docker instalado e em funcionamento.
- Permissões de execução para scripts.


# Execução do código

## Criar rede
docker network create desafio1-net
## Construir imagens
docker build -t desafio1-server ./server
docker build -t desafio1-client ./client
## Subir containers na rede
docker run -d --name server --network desafio1-net -p 8080:8080 desafio1-server
docker run -d --name client --network desafio1-net desafio1-client
## Validar comunicação
docker logs -f client
docker logs -f server











# Objetivo
    Demonstrar comunicação entre dois containers via rede Docker customizada.
# Passos
- Criar rede com docker network create desafio1-net.
- Construir imagens com docker build.
- Executar containers conectados à rede.
- O cliente envia requisições periódicas ao servidor Flask na porta 8080.
- Logs podem ser visualizados com:
    docker logs client
    docker logs server

## Criar rede customizada
docker network create desafio1-net

## Build das imagens
docker build -t desafio1-server ./server
docker build -t desafio1-client ./client

## Subir containers conectados à rede
docker run -d --name server --network desafio1-net desafio1-server
docker run -d --name client --network desafio1-net desafio1-client
