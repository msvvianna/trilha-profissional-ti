# Docker — Do Básico ao Avançado

Material de estudos e laboratório prático de Docker, abrangendo imagens, containers, volumes, redes, Dockerfile, Docker Compose e gerenciamento de recursos.

**Curso de referência:** [Docker Básico ao Avançado](https://gitlab.com/docker-basico-ao-avancado)

---

## 1. Comandos básicos e informações do Docker

### Ocultando comandos antigos da CLI

```bash
export DOCKER_HIDE_LEGACY_COMMANDS=true
docker --help

unset DOCKER_HIDE_LEGACY_COMMANDS
```

### Consultando informações do Docker

```bash
docker system info
```

---

## 2. Gerenciamento de imagens Docker

### docker image pull

Baixando imagens do Docker Hub:

```bash
docker image pull nginx:1.22.0
docker image pull nginx:1.23.1
docker image pull nginx:latest
docker image pull busybox
docker image pull alpine:3.16.2
```

### docker image ls

Listando imagens disponíveis localmente:

```bash
docker image ls
```

### docker image inspect

Consultando detalhes de uma imagem:

```bash
docker image inspect alpine:3.16.2
docker image inspect nginx:latest
docker image inspect nginx
```

### docker image save

Exportando imagens para arquivos TAR:

```bash
docker image save alpine:3.16.2 -o alpine.tar
docker image save nginx -o nginx.tar
```

### docker image rm

Removendo imagens:

```bash
docker image rm alpine:3.16.2
docker image rm nginx:latest
docker image rm <id-da-imagem>
```

### docker image load

Importando imagens a partir de arquivos TAR:

```bash
docker image load -i alpine.tar

docker image rm nginx:1.22.0

docker image load -i nginx.tar
```

---

## 3. Gerenciamento de containers Docker

### docker container ls

Listando containers:

```bash
docker container ls
docker container run -d nginx:1.23.1
docker container stop <id-do-container>

docker container ls -a
docker container rm <id-do-container>
```

### docker container run — Executando o primeiro container

```bash
docker container run nginx:1.23.1

docker container run nginx:1.23.1 ls

docker container run --entrypoint /bin/bash nginx:1.23.1
```

### docker container run — Segundo plano e modo interativo

```bash
# Executando em segundo plano
docker container run -d nginx:1.23.1

# Modo interativo
docker container run -i --entrypoint /bin/sh nginx:1.23.1

# Terminal interativo
docker container run -it --entrypoint /bin/sh nginx:1.23.1
```

### docker container run — Remoção automática e nomeação

```bash
# Removendo automaticamente após a finalização
docker container run --rm nginx:1.23.1

# Definindo um nome para o container
docker container run -d --name nginx nginx:1.23.1
```

### docker container create/start/stop/kill/pause/unpause/rm

Gerenciando o ciclo de vida dos containers:

```bash
docker container create --name nginx-2 nginx:1.23.1

docker container start nginx-2

docker container stop nginx-2

docker container start nginx-2

docker container kill nginx-2

docker container start nginx-2

docker container pause nginx-2

docker container unpause nginx-2

docker container rm <nome-do-container>

docker container rm <id-do-container>

docker container rm nginx-2 --force
```

### docker container restart/rename/wait

```bash
# Restart
docker container run --name nginx-restart nginx:1.23.1
docker container restart nginx-restart

# Rename
docker container rename <nome-original-do-container> nginx-renamed

# Wait
docker container run --name nginx-wait nginx:1.23.1
docker container wait nginx-wait
```

### docker container run — Mapeamento de portas

Associando uma porta do host a uma porta do container:

```bash
docker container run --name nginx-port -p 8080:80 nginx:1.23.1

docker container start nginx-port

docker container stop nginx-port

# Publicando portas automaticamente
docker container run -dt --name mysql --entrypoint /bin/sh -P mysql:8.0.30
```

### docker container inspect/port/diff/logs

```bash
# Inspecionando o container
docker container inspect nginx-renamed

# Consultando portas publicadas
docker container port mysql

# Verificando alterações no filesystem
docker container run -it --name alpine-diff alpine:3.16.2
docker container diff alpine-diff

# Consultando logs
docker container run -d --name nginx-logs -p 8000:80 nginx:1.23.1

docker container logs nginx-logs

# Acompanhando logs em tempo real
docker container logs nginx-logs -f
```

### docker container exec/cp

Executando comandos dentro dos containers:

```bash
# Acessando o container
docker container exec -it nginx-logs bash

# Executando comandos sem abrir terminal interativo
docker container exec nginx-logs ls

# Criando arquivo no container
docker container exec nginx-logs touch file-test
```

Copiando arquivos entre host e container:

```bash
# Criando arquivo no host
echo "Arquivo criado no container" > container-file

# Copiando arquivo do container para o host
docker container cp nginx-logs:/container-file .

# Criando diretório
mkdir cp-example

# Copiando arquivo para um destino específico
docker container cp nginx-logs:/container-file <path-completo-para-destino-do-arquivo>

# Criando arquivo no host
echo "Arquivo criado no host" > host-file

# Copiando arquivo do host para o container
docker container cp <path-completo-do-arquivo-de-origem> nginx-logs:/host-file
```

### docker container run — Variáveis de ambiente, hostname e Read Only

```bash
# Variáveis de ambiente
docker container run -it --name alpine-environment \
-e VAR1=abc123 \
-e VAR2=def456 \
alpine:3.16.2

docker container inspect alpine-environment

# Filesystem somente leitura
docker container run -it --name alpine-read-only --read-only alpine:3.16.2

# Container Ubuntu
docker container run -it --name ubuntu ubuntu:18.04

# Definindo hostname
docker container run -it --name ubuntu-hostname --hostname curso-docker ubuntu:18.04
```

### docker container run — Health Check

```bash
# Verificando arquivo existente
docker container run -d --name nginx-healthcheck --rm \
--health-cmd "cat /usr/share/nginx/html/index.html" \
nginx:1.23.1

docker container stop nginx-healthcheck

# Verificando arquivo inexistente
docker container run -d --name nginx-healthcheck --rm \
--health-cmd "cat /usr/share/nginx/html/home.html" \
nginx:1.23.1

# Configurando parâmetros do Health Check
docker container run -d --name nginx-healthcheck --rm \
--health-cmd "cat /usr/share/nginx/html/home.html" \
--health-interval 500ms \
--health-retries 3 \
--health-start-period 5s \
nginx:1.23.1

docker container inspect nginx-healthcheck
```

### docker container commit

Criando uma imagem a partir de um container:

```bash
docker container run -dt --name alpine-commit alpine:3.16.2

docker container exec -it alpine-commit sh

# Criando arquivo dentro do container
echo "Arquivo criado no container" > container-file

# Criando imagem
docker container commit alpine-commit alpine:custom

# Criando imagem pausando o container durante o commit
docker container commit -p alpine-commit alpine:custom

# Executando container a partir da imagem customizada
docker container run -it --name alpine-custom-commit alpine:custom
```

### docker container export

Exportando o filesystem de um container:

```bash
docker container run -dt --name alpine-export alpine:3.16.2

docker container exec -it alpine-export sh

# Instalando curl
apk add curl

# Criando arquivo
echo "Arquivo criado no container" > container-file

# Exportando filesystem
docker container export alpine-export -o alpine-export.tar
```

### docker image import

Importando um filesystem exportado:

```bash
docker image import alpine-export.tar alpine:export

docker container run -it --name alpine-import --entrypoint /bin/sh alpine:export

docker container run -it --name alpine-test-curl alpine:3.16.2
```

---

## 4. Gerenciamento de recursos e desempenho

### docker container run — Limitando recursos

```bash
# Limitando CPU e memória
docker container run -dt --name ubuntu-resource \
--cpus 0.1 \
-m 100m \
ubuntu:18.04

docker system info

# Testando limite de memória
docker container run -dt --name ubuntu-oom-killed \
--cpus 0.1 \
-m 10m \
ubuntu:18.04 \
/bin/sh -c "dd if=/dev/zero of=/dev/null bs=100M"

docker container inspect ubuntu-oom-killed
```

### docker container stats/top/update

```bash
# Estatísticas dos containers
docker container stats

# Acessando container
docker container exec -it ubuntu-resource bash

# Instalando ferramentas de teste
apt-get update && apt-get install -y stress bash

# Testando CPU
stress -c 4 -t 20

# Testando utilização de recursos
dd if=/dev/zero of=/dev/null bs=1G
dd if=/dev/zero of=/dev/null bs=50M

# Processos em execução
docker container top ubuntu-resource
docker container top nginx-healthcheck

# Criando container sem limites explícitos
docker container run -dt --name ubuntu-no-limits ubuntu:18.04

docker container exec -it ubuntu-no-limits bash

# Atualizando limites
docker container update --cpus 0.8 -m 120M --memory-swap 150M ubuntu-no-limits
```

### docker container run — Pull Policy, Restart Policy e Privileged

```bash
# Pull Policy
docker container run -dt --name alpine-pull-policy --rm alpine:3.16.2

docker container stop alpine-pull-policy

docker container run -dt --name alpine-pull-policy --rm --pull always alpine:3.16.2

docker container run -dt --name alpine-pull-policy --rm --pull never alpine:3.14

# Restart Policy
docker container run -dt --name terraform-restart \
--restart on-failure:5 \
hashicorp/terraform sdkjasdklf

docker container inspect terraform-restart

docker container run -dt --name alpine-restart \
--restart unless-stopped \
alpine:3.16.2 sleep 10

docker container stop alpine-restart

docker container run -dt --name alpine-restart \
--restart always \
alpine:3.16.2

# Privileged
docker container run -it --name alpine-no-privileged alpine:3.16.2

mount -t tmpfs none /mnt

docker container run -it --name alpine-privileged --privileged alpine:3.16.2
```

### docker system df/events

```bash
# Espaço utilizado pelo Docker
docker system df

# Detalhamento do espaço utilizado
docker system df -v

# Eventos do Docker
docker system events

# Gerando eventos
docker container run -dt --name alpine-events alpine:3.16.2

docker image pull alpine

docker container stop alpine-events

docker container rm alpine-events
```

---

## 5. Camadas de imagens e containers

### Visualizando camadas no host Linux

```bash
docker image pull nginx:1.23.1

# Diretório de armazenamento do Docker
cd /var/lib/docker

cd overlay2

# Criando container
docker container run -dt --name nginx nginx:1.23.1

# Inspecionando container
docker container inspect nginx

# Verificando alterações
docker container diff nginx

# Acessando container
docker container exec -it nginx bash

mkdir exemplo

echo "Arquivo criado no container" > container-file

echo "Linha criada no host" >> container-file
```

---

## 6. Construindo imagens com Dockerfile

### docker image build

```bash
# Build simples
docker image build .

# Inspecionando imagem
docker image inspect <id-da-imagem>

# Build com tag
docker image build -t alpine:curso-docker-1.0 .

# Build utilizando argumentos
docker image build -t alpine:curso-docker-2.0 \
--build-arg TAG=3.13 \
--build-arg CONTAINER_NAME_ARG="Container B" .

docker image inspect alpine:curso-docker-2.0

# Build utilizando Dockerfile personalizado
docker image build -t alpine:curso-docker-3.0 \
-f from-arg-env-label/Dockerfile-custom \
--build-arg CONTAINER_NAME_ARG="Container C" \
from-arg-env-label/

docker image inspect alpine:curso-docker-3.0
```

### Dockerfile — COPY, ADD, WORKDIR e RUN

```bash
# Criando arquivos
touch add-files/file{1..30}

# Criando arquivo TAR
tar -czvf copy-add-workdir-run/add-files.tar.gz add-files/

# Build das imagens
docker image build -t ubuntu:curso-docker-1.0 .

docker container run -it --name ubuntu-dockerfile ubuntu:curso-docker-1.0

docker image build -t ubuntu:curso-docker-2.0 .
```

### Dockerfile — ENTRYPOINT e CMD

```bash
docker image build -t ansible:alpine-1.0 .

docker container run --rm --name ansible ansible:alpine-1.0

# Executando Ansible Ping
docker container run --rm --name ansible \
-e ANSIBLE_HOST_KEY_CHECKING=false \
ansible:alpine-1.0 \
all -i <ip-da-maquina>, \
-m ping \
--extra-vars "ansible_user=<user-da-maquina> ansible_password=<password>"

docker image build -t ansible:alpine-2.0 .

docker container run --rm --name ansible ansible:alpine-2.0
```

### Dockerfile — EXPOSE, VOLUME e USER

```bash
# Container original
docker container run -dt --rm --name nginx-original nginx:1.23.3-alpine

# Copiando configurações
docker container cp nginx-original:/etc/nginx/conf.d/default.conf default.conf

docker container cp nginx-original:/etc/nginx/nginx.conf nginx.conf

docker container stop nginx-original

# Criando imagem customizada
docker image build -t nginx:custom .

# Executando imagem customizada
docker container run -it --rm --name nginx-custom -p 8000:8010 nginx:custom

docker container inspect nginx-custom

# Volumes
docker volume ls

# Acessando container
docker container exec -it nginx-custom sh

ps

# Novo container original
docker container run -dt --rm --name nginx-original nginx:1.23.3-alpine

docker container exec -it nginx-original sh
```

### Dockerfile — SHELL

```bash
docker container run -dt --rm --name ubuntu ubuntu

docker container exec -it ubuntu sh

docker container exec -it ubuntu bash

mkdir sh
mkdir bash

touch file-{0..10}

# Build
docker image build -t ubuntu:shell-1 .

docker container run -it --rm --name ubuntu-shell-1 ubuntu:shell-1

docker image build -t ubuntu:shell-2 .

docker container run -it --rm --name ubuntu-shell-2 ubuntu:shell-2
```

### Dockerfile — STOPSIGNAL e HEALTHCHECK

```bash
docker container run -dt --rm --name alpine alpine

docker container inspect alpine

docker container inspect nginx-original

# Build
docker image build -t nginx:stop-health .

docker container run -dt --rm --name nginx-stop-health nginx:stop-health

docker container inspect nginx-stop-health
```

### Dockerfile — ONBUILD

```bash
docker image build -t nginx:onbuild .

docker image build -t nginx:use-onbuild-1 .

docker container run -dt --rm --name nginx-use-onbuild-1 \
-p 8080:80 \
nginx:use-onbuild-1

docker image build -t nginx:use-onbuild-2 .

docker container stop nginx-use-onbuild-1

docker container run -dt --rm --name nginx-use-onbuild-2 \
-p 8080:80 \
nginx:use-onbuild-2
```

---

## 7. Registries e publicação de imagens

### docker login

```bash
# Login com usuário e token
docker login -u <username> -p <token>

# Logout
docker logout

# Login interativo
docker login -u <username>

# Login em registry específico
docker login <server> -u <username>

# Login na AWS ECR
aws ecr get-login-password --region <region> | \
docker login <server> -u AWS --password-stdin

docker logout <server>
```

### docker image tag/push

```bash
# Construindo imagem
docker image build -t alpine:curl-1.0 .

# Criando tag para o registry
docker image tag alpine:curl-1.0 <registry>/alpine:curl-1.0

# Publicando imagem
docker image push <registry>/alpine:curl-1.0
```

### docker image history

Consultando histórico de camadas:

```bash
docker image history nginx:1.23.3-alpine
```

---

## 8. Gerenciamento de processos e attach

### docker container attach

```bash
# Build da imagem
docker image build -t python:attach .

# Executando container
docker container run -it --rm --name python python:attach

# Executando em segundo plano
docker container run -d -it --rm --name python python:attach

# Conectando ao processo principal
docker container attach --detach-keys=ctrl-a,ctrl-b python
```

---

## 9. Cache e otimização de builds

### Cache no Build

```bash
# Builds utilizando cache
docker image build -t ubuntu:cache .

docker image build -t ubuntu:cache-2 .

# Build sem cache
docker image build -t ubuntu:cache-3 --no-cache .

docker image build -t ubuntu:cache-4 .

docker image build -t ubuntu:cache-5 .

# Publicando imagem para utilizar como cache
docker image tag ubuntu:cache <registry>/ubuntu:cache

docker image push <registry>/ubuntu:cache

# Removendo imagens locais
docker image rm ubuntu:cache
docker image rm ubuntu:cache-2
docker image rm ubuntu:cache-3
docker image rm ubuntu:cache-4
docker image rm ubuntu:cache-5
docker image rm <registry>/ubuntu:cache

# Build utilizando cache externo
docker image build -t ubuntu:cache --cache-from <registry>/ubuntu:cache
```

### Build com múltiplos estágios (Multi-stage Build)

```bash
# Sem Multi-stage
docker image build -t java:sem-multi-stage .

docker container run -it --rm --name java java:sem-multi-stage

# Com Multi-stage
docker image build -t java:com-multi-stage .

docker container run -it --rm --name java java:com-multi-stage
```

### Arquivo .dockerignore

```bash
docker image build -t alpine:dockerignore .

docker container run --rm --name alpine:dockerignore ls -lh

docker container run --rm --name alpine:dockerignore ls -lh dir

docker image build -t alpine:dockerignore-2 .

docker container run --rm --name alpine:dockerignore-2 ls -lh

docker container run --rm --name alpine:dockerignore-2 ls -lh dir

docker image build -t alpine:dockerignore-3 .

docker container run --rm --name alpine:dockerignore-3 ls -lh

docker container run --rm --name alpine:dockerignore-2 ls -lh dir
```

---

## 10. Gerenciamento de volumes

### docker volume create/ls

```bash
# Listando volumes
docker volume ls

# Criando volumes
docker volume create meu-volume

docker volume create --name meu-volume-2
```

### docker container run — Associando volume ao container

```bash
# Associando volume ao container Alpine
docker container run -it --rm --name alpine \
-v meu-volume:/mnt/meu-volume \
alpine:3.17

echo "Este é um arquivo dentro do volume" > file.txt

# Segundo container utilizando o mesmo volume
docker container run -it --rm --name alpine-2 \
-v meu-volume:/mnt/meu-volume \
alpine:3.17

# Associando volume ao Nginx
docker container run -it --rm --name nginx \
--entrypoint /bin/sh \
-v meu-volume-2:/usr/share/nginx/html \
nginx:1.23.3-alpine

cd /usr/share/nginx/html

echo "index.html foi alterado" > index.html

# Segundo container utilizando o mesmo volume
docker container run -it --rm --name nginx-2 \
--entrypoint /bin/sh \
-v meu-volume-2:/usr/share/nginx/html \
nginx:1.23.3-alpine
```

### docker volume inspect/rm

```bash
docker volume inspect meu-volume

docker volume rm <id-volume>

docker volume rm meu-volume-2
```

### Encontrando um volume em um host Linux

```bash
# Criando volume
docker volume create meu-volume

# Consultando localização
docker volume inspect meu-volume

# Acessando diretório do volume
cd /var/lib/docker/volumes/meu-volume/_data

# Montando volume no container
docker container run -it --rm --name alpine \
-v meu-volume:/mnt/meu-volume \
alpine:3.17

cd /mnt/meu-volume

# Criando arquivos
echo "Arquivo salvo no volume" > file.txt

echo "linha adicional" >> file.txt
```

### docker container run — Bind Mount

Associando um diretório do host ao container:

```bash
docker container run -it --rm --name alpine \
-v <path-completo-host>:/mnt/bind-mount \
alpine:3.17
```

---

## 11. Gerenciamento de redes Docker

### docker network create/ls

```bash
# Listando redes
docker network ls

# Criando rede
docker network create minha-bridge
```

### docker container run — Conectando containers às redes

```bash
# Rede Bridge
docker container run -dt --name bridge \
--entrypoint /bin/sh \
alpine:3.17

docker container inspect bridge

# Rede Host
docker container run -dt --name host \
--entrypoint /bin/sh \
--network host \
alpine:3.17

docker container inspect host

# Rede None
docker container run -dt --name none \
--entrypoint /bin/sh \
--network none \
alpine:3.17

docker container inspect none
```

### docker network inspect/rm

```bash
# Inspecionando rede
docker network inspect minha-bridge

# Removendo rede
docker network rm minha-bridge
```

### Analisando rede do tipo Bridge

```bash
# Criando imagem para os testes
docker image build -t alpine:network .

# Criando rede Bridge
docker network create -d bridge minha-bridge

# Containers na rede padrão
docker container run -it --rm --name net01 alpine:network

docker container run -it --rm --name net02 alpine:network

# Inspecionando containers
docker container inspect net01

docker container inspect net02

# Consultando interfaces
ifconfig

# Containers na rede personalizada
docker container run -it --rm --name net03 \
--network minha-bridge \
alpine:network

docker container run -it --rm --name net04 \
--network minha-bridge \
alpine:network

# Testando conectividade
ping <ip-container>
```

### Analisando rede do tipo Host

```bash
docker container run -it --rm --name net-host \
--network host \
alpine:3.17

ifconfig
```

### Analisando rede do tipo None

```bash
docker container run -it --rm --name net-none \
--network none \
alpine:network

docker container run -it --rm --name net-bridge alpine:network
```

### docker network connect/disconnect

```bash
# Criando containers
docker container run -it --rm --name net01 alpine:network

docker container run -it --rm --name net02 alpine:network

# Desconectando da rede Bridge padrão
docker network disconnect bridge net01

# Reconectando à rede Bridge padrão
docker network connect bridge net01

# Conectando à rede personalizada
docker network connect minha-bridge net01

# Inspecionando container
docker container inspect net01
```

---

## 12. Docker Compose

### Services no Docker Compose

```bash
docker compose up -d

docker compose ls

docker compose down
```

### Build no Service do Docker Compose

```bash
docker compose up -d

docker compose down
```

### Volumes no Docker Compose

```bash
docker compose up -d

docker compose down

# Removendo também os volumes
docker compose down --volumes
```

### Network no Docker Compose

```bash
docker compose up -d

docker compose down
```

---

## 13. Docker na AWS e Azure

### Criando imagem Docker para utilizar na AWS e Azure

```bash
# Build da imagem
docker image build -t <registry>/nginx:aws-azure .

# Publicando imagem
docker image push <registry>/nginx:aws-azure
```

---

## 14. Limpeza e manutenção do Docker

### docker image/container/volume/network prune

```bash
# Removendo imagens não utilizadas
docker image prune -af

# Removendo containers parados
docker container prune -f

# Removendo volumes não utilizados
docker volume prune -f

# Removendo redes não utilizadas
docker network prune -f
```

### docker system prune

Limpeza geral dos recursos não utilizados:

```bash
docker system prune -af --volumes
```

> **Atenção:** Os comandos `prune` podem remover recursos importantes. Revise o impacto antes de executar, especialmente em ambientes de produção. O parâmetro `-a` amplia a remoção de imagens não utilizadas e `--volumes` permite remover volumes não utilizados.

---

## Referências

- [Curso Docker Básico ao Avançado — GitLab](https://gitlab.com/docker-basico-ao-avancado)
- [Documentação oficial Docker](https://docs.docker.com/)
- [Docker CLI Reference](https://docs.docker.com/reference/cli/docker/)