# README
Este README descreve uma solução com dois microsserviços independentes, comunicando-se via HTTP: um serviço A que retorna usuários em JSON e um serviço B que consome A e exibe informações combinadas. Inclui arquitetura, decisões técnicas, funcionamento detalhado e instruções passo a passo para subir e testar com Docker.
# Descrição da solução, arquitetura e decisões técnicas

## Objetivo:
Demonstrar comunicação HTTP direta entre dois microsserviços isolados, cada um com seu próprio Dockerfile, sem gateway.
## Arquitetura: 
Dois serviços em uma rede Docker interna nomeada; descoberta por hostname de container; comunicação via HTTP simples.
## Decisões técnicas:
- Tecnologia: Flask (leve, rápido de iniciar), Requests para consumo HTTP.
- Isolamento: Dockerfiles separados por serviço; imagens e containers nomeados em minúsculas.
- Rede: Rede Docker customizada para DNS interno e isolamento.
- Interface: Endpoints explícitos e estáveis, retornos claros (JSON no A, HTML/texto no B).
## Critérios atendidos:
 Comunicação funcional, isolamento por Dockerfiles, explicação de arquitetura/endpoints, clareza e originalidade com mensagens formatadas.

# Explicação detalhada do funcionamento

## Containers e rede

### Microsserviço A (Producer):
- Endpoint: GET /users retorna lista JSON de usuários.
- Porta interna: 5000; pode ser publicada no host para testes.
- Papel: Fonte de dados (estado estático ou semiestático).
### Microsserviço B (Consumer):
- Endpoint: GET /info consome servicea:5000/users, transforma e exibe frases.
- Porta interna: 6000; publicada no host para acesso externo.
- Papel: Composição/transformação (camada de orquestração simples).
### Rede Docker:
- Nome: desafio4-net.
- DNS interno: servicea e serviceb resolvem automaticamente seus IPs na rede.
- Comunicação: HTTP direta, sem gateway ou balanceador.

## Microsserviços, endpoints e fluxos

### Microsserviço A:
- Endpoint principal: GET /users
- Resposta: JSON com campos id, nome, ativo_desde.
### Microsserviço B:
- Endpoint principal: GET /info
- Fluxo:
    - Passo 1: Realiza GET http://servicea:5000/users.
    - Passo 2: Converte JSON em frases: “Usuário X ativo desde AAAA-MM-DD”.
    - Passo 3: Retorna texto/HTML simples com cada linha separada por <br>.

# Instruções de execução passo a passo

## Pré-requisitos
- Docker e Docker Compose instalados.
- Nomes em minúsculas: imagens e containers em minúsculas para evitar erros de referência.
- Permissões: arquivos acessíveis; não é necessário chmod no Windows, mas em Linux/macOS use chmod +x se tiver scripts.
## Execução com Docker Compose

### Construir e subir serviços:
docker compose up -d --build
### Verificar containers ativos:
docker ps

## Testar endpoints:

### Service A:
curl http://localhost:5000/users
### Service B:
curl http://localhost:6000/info
### Saída esperada (B):
Usuário Artur ativo desde 2021-05-10
Usuário Maria ativo desde 2022-01-20
Usuário João ativo desde 2023-03-15
### Logs do consumidor (B):
docker logs -f serviceb
### Logs do produtor (A):
docker logs -f servicea
