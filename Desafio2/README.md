# README
Este README descreve uma solução para demonstrar persistência de dados usando volumes Docker, com um banco PostgreSQL e um serviço leitor que valida os dados após recriação do container. Inclui arquitetura, decisões técnicas, funcionamento detalhado e instruções passo a passo para subir e testar.
# Descrição da solução da arquitetura
Dois serviços orquestrados por Docker Compose:
- Banco de dados (PostgreSQL): inicializado com um script SQL, armazena dados em um volume nomeado que persiste fora do ciclo de vida do container.
- Leitor (psql via imagem do PostgreSQL): aguarda o banco subir e executa uma consulta para demonstrar que os dados existem e persistem.
# Decisões técnicas 
- PostgreSQL com volume nomeado: uso de volumes: montando /var/lib/postgresql/data para garantir que dados sobrevivam à remoção do container.
- Script de inicialização: init.sql injetado via /docker-entrypoint-initdb.d para criar tabela e inserir dados sem ferramentas externas.
- Serviço leitor separado: valida comunicação e persistência, testando consulta após recriação do container de banco.
- Compose simples e claro: facilita execução, limpa a distinção entre persistência (volume) e ciclo de containers (criar/remover/recriar).
# Explicação detalhada do funcionamento

## Containers, rede e volumes

### Container postgres:
- Imagem: postgres:15.
- Dados persistidos: volume nomeado desafio2-data montado em /var/lib/postgresql/data.
- Inicialização: monta ./db/init.sql em /docker-entrypoint-initdb.d/init.sql, executado automaticamente na primeira criação do banco.
- Rede: rede interna padrão do Compose, permitindo acesso pelo hostname postgres.
### Container reader:
- Imagem: postgres:15.
- Fluxo: aguarda alguns segundos e executa psql apontando para postgres, mostrando registros da tabela usuarios.
- Volume nomeado: criado e gerenciado pelo Docker, não é removido ao deletar o container. Ao recriar o postgres, ele reaproveita o conteúdo do volume, mantendo o cluster e dados.

## Fluxo operacional
- Primeira subida: Compose cria o volume, inicia o Postgres e executa init.sql (somente se o volume estiver vazio). O leitor conecta e exibe os registros.
- Remoção do container de banco: o container é apagado, mas o volume e dados permanecem.
- Recriação do banco: um novo container reaponta para o mesmo volume, o banco inicia com os dados já existentes, e a consulta demonstra persistência.

# Instruções de execução passo a passo

## Subir os serviços

### - Criar e iniciar:
docker compose up -d
### Verificar containers:
docker ps
### Checar saída do leitor:
docker logs desafio2-reader

## Comprovar persistência

### Remover o container de banco:
docker rm -f desafio2-postgres
### Recriar apenas o banco (volume permanece):
docker compose up -d postgres
### Consultar novamente:
docker exec -it desafio2-postgres psql -U user -d desafio2db -c "SELECT * FROM usuarios;"







Objetivo:
Demonstrar persistência de dados usando volumes Docker.Passos- Criar volume nomeado (desafio2-data).
- Subir container PostgreSQL com volume montado.
- Inserir dados via script init.sql.
- Remover container e recriar.
- Mostrar que os dados persistem no volume.

PASSO A PASSO:
- Subir containers
    docker compose up -d
- Verificar dados inseridos
    docker logs desafio2-reader
- Deve mostrar a tabela usuarios com os nomes inseridos.
- Remover container principal
    docker rm -f desafio2-postgres
- Recriar container
docker compose up -d postgres
- Conectar novamente e verificar persistência
docker exec -it desafio2-postgres psql -U user -d desafio2db -c "SELECT * FROM usuarios;"


