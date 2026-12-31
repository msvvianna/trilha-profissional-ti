# Linux

## 📅 28/12/2026

### Aula 1 – Introdução sobre o curso

## 📅 29/12/2026

### Aula 2 – O que são distribuições?

#### 1. O que é Kernel e Shell?

- **Kernel (núcleo):** É a parte central do sistema operacional. Responsável por gerenciar o hardware, memória, processador, dispositivos e processos, permitindo a comunicação entre o software e o hardware.
- **Shell (interpretador de comandos):** É a interface que permite ao usuário interagir com o sistema operacional por meio de comandos. Recebe os comandos, interpreta e solicita ao Kernel que execute as operações.

![Imagem 1](../img/Linux/01.png)

#### 2. O que é uma distribuição e o que ela faz?

**Distribuição Linux:** É um sistema operacional baseado no Kernel Linux, que reúne o Kernel, ferramentas, bibliotecas, gerenciador de pacotes e aplicativos.

Sua função é fornecer um ambiente completo e pronto para utilização, facilitando a instalação, configuração e administração do sistema.

![Imagem 2](../img/Linux/02.png)

**Exemplos de distribuições:** Red Hat Enterprise Linux (RHEL), Rocky Linux, Ubuntu, Debian e Fedora.

![Imagem 3](../img/Linux/03.png)

## 📅 30/12/2026

### Aula 3 – CentOS 7

### CentOS descontinuado (EOL)

O CentOS foi descontinuado, mas ainda é amplamente utilizado em ambientes corporativos e continuará funcionando por algum tempo.

**Você pode continuar utilizando o CentOS durante o treinamento**, sem maiores problemas. Os conhecimentos apresentados são aplicáveis a praticamente qualquer distribuição Linux, especialmente às distribuições baseadas em Red Hat.

> **Observação:** O CentOS 7 encerrou seu ciclo de vida (End of Life - EOL) em 30/06/2024 e não recebe mais atualizações oficiais de segurança.

## Rocky Linux

Caso prefira utilizar um sistema mais recente e com suporte ativo, recomendo uma distribuição compatível com Red Hat Enterprise Linux (RHEL), como o Rocky Linux.

- [**Download Rocky Linux**](https://rockylinux.org/download)

## Download do CentOS 7

Alguns repositórios oficiais foram descontinuados, dificultando o download das imagens ISO do CentOS 7.

Uma alternativa é utilizar o FTP da Unicamp, que disponibiliza as imagens ISO:

- [**Download CentOS 7 - FTP Unicamp**](https://ftp.unicamp.br/pub/centos/7/isos/x86_64/)

## Corrigindo o erro: Could not resolve host: mirrorlist.centos.org

Ao executar comandos utilizando o `yum` em uma instalação limpa do CentOS 7, você poderá encontrar o seguinte erro:

### Mensagem de erro

```bash
[root@localhost yum.repos.d]# yum update

Loaded plugins: fastestmirror
Loading mirror speeds from cached hostfile

Could not retrieve mirrorlist
http://mirrorlist.centos.org/?release=7&arch=x86_64&repo=os&infra=stock

error was
14: curl#6 - "Could not resolve host: mirrorlist.centos.org; Unknown error"

One of the configured repositories failed (Unknown),
and yum doesn't have enough cached data to continue.
```

### Causa do problema

Esse problema ocorre porque os endereços antigos dos repositórios e servidores de mirrors do CentOS 7 foram descontinuados.

Para solucionar, podemos alterar os arquivos de configuração dos repositórios (`.repo`), substituindo os endereços antigos pelos repositórios mantidos no **CentOS Vault**.

### Solução

Execute os comandos abaixo em um terminal com privilégios de `root`:

```bash
# 1. Substituir mirror.centos.org por vault.centos.org
sed -i 's/mirror.centos.org/vault.centos.org/g' /etc/yum.repos.d/*

# 2. Habilitar as configurações de baseurl
sed -i 's/^#.*baseurl=http/baseurl=http/g' /etc/yum.repos.d/*

# 3. Desabilitar as configurações de mirrorlist
sed -i 's/^mirrorlist=http/#mirrorlist=http/g' /etc/yum.repos.d/*.repo
```

### Validando a configuração

Após executar os comandos, limpe o cache do `yum` e atualize os metadados dos repositórios:

```bash
yum clean all
yum makecache
yum update
```

Se tudo estiver configurado corretamente, o `yum` voltará a utilizar os repositórios disponíveis no CentOS Vault.

> **Importante:** O CentOS Vault disponibiliza pacotes históricos, mas não fornece atualizações de segurança. Para ambientes de produção, considere migrar para Rocky Linux ou outra distribuição com suporte ativo.

## 📅 /12/2026

### Aula 4 – Aviso

### Aula 5 – Instalação do CentOS 7

### Aula 6 – Instalação CentOS 7 - ATUALIZADO

### Aula 7 – Instalação do Rocky Linux


