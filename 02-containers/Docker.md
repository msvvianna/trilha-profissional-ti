# Containers: Docker

## 📅 29/12/2026

### Aula 1 – Apresentação

![Imagem 1](../img/Docker/01.png)

![Imagem 1](../img/Docker/02.png)

## 📅 30/12/2026

### Aula 2 – Introdução ao Docker

![Imagem 1](../img/Docker/03.png)

![Imagem 1](../img/Docker/04.png)

![Imagem 1](../img/Docker/05.png)

## 📅 31/12/2026

### Aula 3 – Comandos a serem utilizados

**Vide comandos em docker-comandos.md**

## 📅 01/01/2027

### Aula 4 – Instalação do docker Engine e docker desktop

![Imagem 1](../img/Docker/06.png)


## 📅 02/01/2027

### Aula 5 – Instalação do docker no Linux (Alma Linux 10)

## Como instalar o Docker sem remover o Podman

1. **Remova apenas o pacote de compatibilidade** (isso mantém o Podman intacto):
```bash
sudo dnf remove podman-docker
```

2. **Adicione o repositório oficial do Docker** (compatível com AlmaLinux/RHEL):
```bash
sudo dnf config-manager --add-repo https://docker.com
```

3. **Instale o Docker Engine:**
```bash
sudo dnf install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```

4. **Inicie e habilite o serviço do Docker:**
```bash
sudo systemctl enable --now docker
```

5. *(Opcional)* **Permita rodar Docker sem `sudo`:**
```bash
sudo usermod -aG docker \$USER
newgrp docker
```

