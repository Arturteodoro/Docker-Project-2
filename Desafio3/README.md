# README
Este README descreve uma aplicação composta por três serviços integrados via Docker Compose: web (Flask), db (PostgreSQL) e cache (Redis). Inclui arquitetura, decisões técnicas, funcionamento detalhado, estrutura de arquivos e instruções passo a passo para subir e testar a comunicação entre os serviços.
# Descrição da solução, arquitetura e decisões técnicas

## Serviços:
- Web (Flask): API simples na porta 5000 que lê/escreve no banco e usa Redis para contar visitas.
- DB (PostgreSQL): persistência de dados, com volume nomeado para armazenamento durável.
- Cache (Redis): contador em memória para requisições, demonstra latência baixa e separação de responsabilidades.
## Arquitetura:
- Rede interna nomeada: desafio3-net conecta os três serviços; resolução de nomes por hostname (web ↔ db ↔ cache).
- Compose com dependências: depends_on garante ordem básica de inicialização; o web só inicia após db e cache.
- Variáveis de ambiente: definidas no docker-compose.yml para parametrizar conexão com db e cache.
## Decisões técnicas:
- Flask + psycopg2 + redis: demonstra integração real com Postgres e Redis sem frameworks pesados.
- Volume no Postgres: separa ciclo de vida do container e dos dados, facilitando repetibilidade dos testes.
- Simplicidade do endpoint: uma rota única que exercita leitura/gravação no banco e contagem no cache.

# Explicação detalhada do funcionamento

## Containers e rede:
- Web: exposto em 5000:5000 no host; na rede interna conecta-se a db:5432 e cache:6379.
- DB: recebe parâmetros (POSTGRES_USER, POSTGRES_PASSWORD, POSTGRES_DB), armazena dados em volume nomeado.
- Cache: executa Redis padrão, acessível por cache na rede Compose.
##   Microsserviços e papéis:
- Web: cria tabela usuarios se não existir, insere um registro inicial e retorna lista de usuários; incrementa chave visitas em Redis a cada chamada.
- DB: persiste registros em Postgres, permitindo ver evolução do estado entre chamadas.
- Cache: mantém o contador de visitas em memória, demonstrando separação entre persistência e cache.
## Fluxo de execução da rota /:
- Passo 1: web conecta ao Redis e incrementa visitas.
- Passo 2: web conecta ao Postgres, cria/usa tabela usuarios, insere um usuário padrão se necessário, e consulta todos os usuários.
- Passo 3: web retorna resposta no formato: “Visitas: N  Usuários: [...]”.

# Instruções de execução passo a passo

## Pré-requisitos
- Docker e Docker Compose instalados.
- Porta 5000 livre no host para acessar a API web.
## Subir os serviços

### Construir e iniciar tudo:
 docker compose up -d --build
### Verificar containers ativos:
docker ps





