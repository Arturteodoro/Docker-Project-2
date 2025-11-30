# README
Este README documenta uma arquitetura com API Gateway centralizando o acesso a dois microsserviços: usuários e pedidos, Ele cobre a solução, decisões técnicas, funcionamento detalhado (containers, rede, fluxos) e instruções passo a passo para subir e testar com Docker Compose
# Descrição da solução, arquitetura e decisões técnicas

## Objetivo: 
Centralizar o acesso a múltiplos serviços por um único ponto de entrada (Gateway), mantendo isolamento e comunicação interna via rede Docker.
## Arquitetura: Três serviços na mesma rede interna:
- Gateway: expõe /users e /orders, delega chamadas aos serviços.
- Service Users: fornece lista JSON de usuários.
- Service Orders: fornece lista JSON de pedidos.
## Decisões técnicas:
- Flask + Requests: leve e suficiente para construir REST e proxy no Gateway.
- Dockerfiles separados: isolamento de build/execução por serviço (nomes e imagens em minúsculas).
- Docker Compose: ele quem vai orquestrar os serviços, rede interna nomeada, depends_on para ordem de inicialização.


# Instruções de execução passo a passo
## Pré-requisitos
- Docker e Docker Compose instalados.
- Arquivos Dockerfile presentes e nomeados exatamente como Dockerfile em cada serviço.
- Imagens e nomes em minúsculas (evita erros de referência no Windows).
## Subir a arquitetura

### Build e subir containers:
docker compose up -d --build
### Verificar containers ativos:
docker ps

## Testar o gateway como ponto único de entrada

### Usuários via Gateway:
curl http://localhost:8080/users
- Resultado esperado: JSON com lista de usuários.
### Pedidos via Gateway:
curl http://localhost:8080/orders
- Resultado esperado: JSON com lista de pedidos.

## Observabilidade e verificação

### Logs do gateway:
docker logs -f gateway

