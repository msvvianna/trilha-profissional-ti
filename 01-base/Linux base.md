# Linux

## 📅 29/12/2026

### Aula 1 – Introdução sobre o curso

**Em uma frase:** Linux é o kernel, o núcleo que faz a ponte entre o hardware e os programas.

**🎭 Analogia:** pense em um restaurante.

| Restaurante | Linux | Papel |
|---|---|---|
| Cozinha | Hardware | Onde o trabalho pesado acontece |
| Gerente | Kernel | Decide quem usa o fogão, e quando |
| Garçom | Shell (Bash) | Leva o seu pedido e traz a resposta |
| Cliente | Você e os programas | Faz os pedidos |

**Pontos-chave**

- O kernel foi criado por Linus Torvalds em 1991 e tem código aberto.
- Está em servidores, nuvem, containers, celulares Android e supercomputadores.
- Em servidores, o terminal é a principal ferramenta de trabalho.

**💻 Exemplo:** faça seus primeiros pedidos ao garçom.

```bash
whoami      # quem sou eu?
pwd         # em que diretório estou?
uname -r    # qual é a versão do kernel?
```

---

## 📅 30/12/2026

### Aula 2 – O que são distribuições?

**Em uma frase:** uma distribuição é o kernel Linux somado a ferramentas, gerenciador de pacotes e configurações, tudo pronto para uso.

**🍕 Analogia:** o kernel é a massa da pizza. Cada distribuição usa essa base e escolhe o próprio recheio.

| Família | Exemplos | Pacote | Gerenciador |
|---|---|---|---|
| Red Hat | RHEL, CentOS, AlmaLinux, Rocky, Fedora | `.rpm` | `dnf` / `yum` |
| Debian | Debian, Ubuntu, Mint | `.deb` | `apt` |
| SUSE | SLES, openSUSE | `.rpm` | `zypper` |

**Pontos-chave**

- O que mais muda entre elas é o gerenciador de pacotes, o ciclo de suporte e o público-alvo.
- Comandos básicos como `ls`, `cd` e `cp` funcionam praticamente igual em todas.

**💻 Exemplo:** descubra o sabor da sua pizza e instale o mesmo programa em duas famílias.

```bash
cat /etc/os-release     # mostra a distribuição e a versão

sudo dnf install tree   # família Red Hat (pode exigir o repositório EPEL)
sudo apt install tree   # família Debian
```

---

## 📅 31/12/2026

### Aula 3 – CentOS 7

**Em uma frase:** o CentOS 7 era a versão gratuita e compatível do Red Hat Enterprise Linux 7 (RHEL 7).

**🚙 Analogia:** é aquele carro antigo e confiável. Rodou anos sem reclamar, mas a fábrica não produz mais peças.

**Ficha técnica**

| Item | CentOS 7 |
|---|---|
| Lançamento | Julho de 2014 |
| Kernel | 3.10 |
| Gerenciador de pacotes | `yum` |
| Sistema de arquivos padrão | XFS |
| Firewall padrão | `firewalld` |
| Fim do suporte | 30/06/2024 |

**Pontos-chave**

- A grande novidade foi o **systemd**, que trouxe o comando `systemctl` para gerenciar serviços.
- Ainda aparece em servidores legados, mas não recebe mais correções de segurança.

**💻 Exemplo:** instale e ligue um servidor web.

```bash
sudo yum install httpd
sudo systemctl enable --now httpd    # inicia agora e em todo boot
systemctl status httpd
```

> ⚠️ Com o fim do suporte, os repositórios originais saíram do ar. Para o `yum` funcionar, é preciso apontá-lo para `vault.centos.org`. Use apenas em laboratório ou durante uma migração.

---

## 📅 01/01/2027

### Aula 4 – CentOS 8 e 9

**Em uma frase:** foi aqui que o CentOS mudou de papel, deixando de ser uma cópia do RHEL para se tornar uma prévia dele.

**🍞 Analogia:** pense em uma padaria.

- **Fedora:** a cozinha de testes, onde nascem as receitas novas.
- **CentOS Stream:** a fornada que sai um pouco antes da versão oficial.
- **RHEL:** o pão na vitrine, com garantia da casa.
- **AlmaLinux e Rocky Linux:** padarias vizinhas com um pão compatível e gratuito.

**Comparativo**

| Item | CentOS Linux 8 | CentOS Stream 9 |
|---|---|---|
| Lançamento | Setembro de 2019 | Dezembro de 2021 |
| Kernel | 4.18 | 5.14 |
| Relação com o RHEL | Vem **depois** (cópia) | Vem **antes** (prévia) |
| Fim do suporte | 31/12/2021 | Previsto para 2027 |

**Pontos-chave**

- O `dnf` substituiu o `yum`, que continua existindo como atalho.
- O Podman passou a ser a ferramenta de containers no lugar do Docker.
- Não existe "CentOS Linux 9": na versão 9, só há o **CentOS Stream 9**.
- Na versão 9, o login de root por senha via SSH vem bloqueado por padrão.

**💻 Exemplo:** confira a versão e rode um container com Podman.

```bash
cat /etc/centos-release     # ex.: CentOS Stream release 9
sudo dnf install podman
podman run --rm quay.io/podman/hello
```

---

## 🧠 Resumo

| Aula | Para lembrar |
|---|---|
| 1 – Introdução | O kernel é o gerente, o shell é o garçom |
| 2 – Distribuições | Mesma massa, recheios diferentes |
| 3 – CentOS 7 | Carro antigo: `yum`, `systemctl` e sem suporte |
| 4 – CentOS 8 e 9 | De cópia a prévia do RHEL: `dnf`, Podman e Stream |
