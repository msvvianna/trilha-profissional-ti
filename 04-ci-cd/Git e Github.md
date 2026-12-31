# Git e Github

## 📅 28/12/2026

### Aula 1 – Introdução do Módulo

### Aula 2 – Introdução ao Git

#### 1. Introdução ao Git

O **Git** é um sistema de controle de versão distribuído utilizado para acompanhar alterações em arquivos e códigos-fonte durante o desenvolvimento de projetos.

Ele permite:

- Registrar o histórico de alterações.
- Recuperar versões anteriores de arquivos.
- Trabalhar em equipe simultaneamente.
- Criar diferentes versões de um projeto.
- Controlar quem realizou cada alteração.

**Exemplo:** Git é muito utilizado por desenvolvedores e profissionais DevOps para controlar versões de aplicações, scripts e arquivos YAML do Kubernetes.

#### 2. Ferramentas centralizadas e descentralizadas

Existem dois modelos principais de controle de versão:

**Centralizado (CVCS)**

Possui um servidor central onde fica armazenado o histórico do projeto. Os usuários precisam se conectar ao servidor para acessar e compartilhar alterações.

Exemplo: SVN (Subversion).

**Descentralizado ou distribuído (DVCS)**

Cada desenvolvedor possui uma cópia completa do repositório, incluindo o histórico de alterações. É possível trabalhar localmente e sincronizar posteriormente com o servidor remoto.

Exemplo: Git.

| Característica          | Centralizado     | Descentralizado |
|-------------------------|------------------|-----------------|
| Histórico               | Servidor central | Cada cópia      |
| Trabalho offline        | Limitado         | Sim             |
| Dependência do servidor | Maior            | Menor           |
| Exemplo                 | SVN              | Git             |

#### 3. Repositório local e remoto

Um repositório é o local onde ficam armazenados os arquivos e o histórico de alterações de um projeto.

- **Repositório local:** fica armazenado no computador do desenvolvedor. Permite criar arquivos, realizar commits e trabalhar sem conexão com a internet.
- **Repositório remoto:** fica hospedado em um servidor ou plataforma, como GitHub, GitLab ou Bitbucket. Permite compartilhar o projeto e trabalhar em equipe.

Principais comandos:

```bash
git clone URL # Clona um repositório remoto
git pull # Atualiza o repositório local
git push # Envia alterações para o remoto
git fetch # Busca atualizações do remoto
```

#### 4. Commit

O **commit** é o registro de um conjunto de alterações realizadas no repositório.

Cada commit possui:

- Identificador único (hash).
- Autor da alteração.
- Data e horário.
- Mensagem descrevendo a mudança.
- Referência ao estado anterior do projeto.

Exemplo:

```bash
git add arquivo.txt
git commit -m "Adiciona arquivo de configuração"
```

O commit registra as alterações no repositório local. Para enviá-las ao repositório remoto, utilizamos:

```bash
git push
```

#### 5. Branches (Ramificações)

Branches são ramificações do projeto que permitem desenvolver funcionalidades, corrigir erros e realizar testes sem modificar diretamente a versão principal.

Exemplo de utilização:

- *main*: versão principal e estável do projeto.
- *develop*: desenvolvimento de novas funcionalidades.
- *feature*: implementação de novas funcionalidades.
- *hotfix*: correção urgente de problemas.

Principais comandos:

```bash
git branch # Lista as branches
git branch feature-login # Cria uma branch
git switch feature-login # Acessa uma branch
git merge feature-login # Integra alterações
git branch -d feature-login # Exclui uma branch
```

![Imagem 1](../img/Git_e_Github/01.png)

### Resumo dos principais conceitos

| Conceito    | Significado                                          |
|-------------|------------------------------------------------------|
| Git         | Sistema de controle de versão.                       |
| Repositório | Local onde ficam os arquivos e histórico do projeto. |
| Local       | Repositório armazenado no computador.                |
| Remoto      | Repositório hospedado em um servidor.                |
| Commit      | Registro de alterações realizadas.                   |
| Branch      | Ramificação independente do projeto.                 |
| Push        | Envia alterações para o remoto.                      |
| Pull        | Busca e integra atualizações do remoto.              |
| Merge       | Combina alterações de diferentes branches.           |
| Clone       | Cria uma cópia local de um repositório remoto.       |

**Para memorizar:** Git controla o histórico das alterações, commit registra as mudanças, branch permite trabalhar em paralelo, push envia alterações e pull atualiza o repositório local.

**Dica para sua carreira DevOps:** dominar Git é fundamental para trabalhar com pipelines CI/CD, GitOps, Kubernetes, OpenShift e versionamento de arquivos de infraestrutura.

### Aula 3 – Como instalar o Git na sua máquina

**Windows:** 
```bash
winget install --id Git.Git -e --source winget
```

**Linux:** 
```bash
sudo dnf install git -y
```

### Aula 4 – Configuração Inicial e Primeiro Repositório Git
Configuração inicial:

```bash
git config --list # Listar configurações
git config --global user.name "Marcos Santana Viana" # Configurar o usuario
git config --global user.email "msvvianna@gmail.com" # Configurar o e-mail
git config --global core.editor code # Escolher o editor
git config --global init.defaultBranch main # Definir a Branch default
git config --list
```
Escopo de configuração:

**Global:** Somente para o usuario que configurou
```bash
cat ~/.gitconfig
```

**Escopo de Sistema:** Configuração para todos os usuários
```bash
sudo git config --system core.editor vim
```

**Escopo de projeto:** Configuração para um projeto especifico

**Hierarquia:** Escopo de projeto > Escopo de Usuario > Escopo de sistema

**Primeiro repositório:**
```bash
mkdir -p /aula/repositorio
git init
cd .git
ls
```

### Aula 5 – Gerenciamento de Arquivos

```bash
cd /aula/repositorio
touch arquivo.txt
git status
git add .
git commit -m "Adicionado arquivo txt"
```

### Aula 6 – Gerenciamento de Commits

# Comandos Git: aula prática

Comandos usados na aula, em ordem lógica de execução, com uma breve explicação de cada um.

## 1. Preparando o ambiente

```bash
mkdir -p aula/repositorio
```
Cria a pasta `repositorio` dentro de `aula`. O `-p` cria também as pastas intermediárias que não existirem.

```bash
cd aula/repositorio
```
Entra na pasta criada.

```bash
touch arquivo.txt
```
Cria um arquivo vazio (se ele já existir, apenas atualiza a data de modificação).

> **Atenção:** na aula, o `touch` foi executado antes do `git init`. A ordem não importa: o Git só passa a controlar o arquivo depois do `git add`.

## 2. Criando o repositório e o primeiro commit

```bash
git init
```
Transforma a pasta atual em um repositório Git, criando a subpasta oculta `.git`, onde fica todo o histórico.

```bash
git add .
```
Adiciona à *staging area* (área de preparação) as alterações da pasta atual e das subpastas, incluindo arquivos novos.

```bash
git commit -m "Adicionado arquivo.txt"
```
Grava no histórico o que está na staging area. O `-m` informa a mensagem do commit.

```bash
git status
```
Mostra a branch atual e a situação dos arquivos: modificados, preparados para commit ou não rastreados. A mensagem `nothing to commit, working tree clean` indica que não há nada pendente.

## 3. Alterando o arquivo

```bash
echo "Oi teste 2" >> arquivo.txt
```
Acrescenta o texto ao final do arquivo. Com `>>` o conteúdo é mantido; com um único `>` ele seria sobrescrito.

```bash
ls
```
Lista os arquivos da pasta.

```bash
git status
```
Agora mostra `arquivo.txt` como `modified`, em *Changes not staged for commit*: foi alterado, mas ainda não passou pelo `git add`.

```bash
git add .
git commit -m "Nova alteração no arquivo.txt"
```
Prepara a alteração e a grava em um novo commit.

## 4. Commit rápido

```bash
echo "Novo teste" >> arquivo.txt
git commit -a -m "Commit rapido para o rquivo.txt"
```
O `-a` prepara automaticamente os arquivos modificados ou removidos, dispensando o `git add`. Só vale para arquivos **já rastreados**: arquivos novos ainda precisam do `git add`.

## 5. Editando e removendo uma linha

```bash
vim arquivo.txt
```
Abre o arquivo no editor Vim. Na aula, o texto `Oi teste 2` foi apagado, deixando uma linha em branco no lugar.

```bash
git commit -a -m "Removendo uma linha do arquivo.txt"
```
Grava essa edição em um novo commit (`8d6d65f`).

## 6. Consultando o histórico

```bash
git log -p arquivo.txt
```
Lista os commits que alteraram o arquivo, do mais recente para o mais antigo. O `-p` exibe também o que mudou em cada um: `+` é linha adicionada e `-` é linha removida. Para sair, pressione `q`.

## 7. Visitando um commit antigo

```bash
git checkout e631eeda572a8715a53b627de495851f1e4773d8
```
Coloca os arquivos no estado daquele commit. O Git entra em *detached HEAD*, ou seja, fora de qualquer branch: ideal para consultar. Os primeiros caracteres do hash já bastam (`git checkout e631eed`).

```bash
cat arquivo.txt
```
Exibe o conteúdo do arquivo, aqui na versão antiga, com as duas linhas.

```bash
git checkout main
```
Volta para a branch `main`, no commit mais recente. Equivalente moderno: `git switch main`.

## 8. Desfazendo commits

```bash
git reset --soft HEAD~1
```
Desfaz o último commit, mas **mantém as alterações** na staging area, prontas para um novo commit. `HEAD~1` significa "um commit antes do atual".

```bash
git status
```
Confirma que a alteração continua lá, em *Changes to be committed*.

```bash
git reset --hard
```
**Descarta** as alterações não commitadas dos arquivos rastreados e volta ao último commit. Sem informar um commit, usa o `HEAD` atual, que na aula já era o `e631eed`. Por isso o `cat` final mostrou de novo as duas linhas.

> **Cuidado:** o que nunca foi commitado e é descartado com `--hard` normalmente não pode ser recuperado. Já um commit desfeito, como o `8d6d65f`, ainda pode ser localizado por um tempo com `git reflog`.

### Tipos de reset

| Comando | Desfaz o commit | Staging area | Arquivos |
|---|---|---|---|
| `git reset --soft HEAD~1` | Sim | Mantém | Mantém |
| `git reset HEAD~1` (padrão, `--mixed`) | Sim | Limpa | Mantém |
| `git reset --hard HEAD~1` | Sim | Limpa | **Descarta as alterações** |

## Resumo rápido

| Comando | O que faz |
|---|---|
| `git init` | Cria o repositório |
| `git status` | Mostra a situação dos arquivos |
| `git add .` | Prepara as alterações para o commit |
| `git commit -m "msg"` | Grava as alterações preparadas |
| `git commit -a -m "msg"` | Prepara e grava arquivos já rastreados |
| `git log -p <arquivo>` | Mostra o histórico com as diferenças |
| `git checkout <hash>` | Visita um commit antigo |
| `git checkout main` | Volta para a branch `main` |
| `git reset --soft HEAD~1` | Desfaz o último commit e mantém as alterações |
| `git reset --hard` | Descarta alterações não commitadas |

## 📅 29/12/2026

### Aula 7 – Ignorando arquivos com .gitignore

```bash
cd aula/repositorio
touch data.log
mkdir -p /bin
touch aula/repositorio/bin/teste.exe
echo "*.log" > .gitignore
echo "bin/" >> .gitignore 

~/aula/repositorio main ❯ git status
On branch main
Untracked files:
  (use "git add <file>..." to include in what will be committed)
	.gitignore

nothing added to commit but untracked files present (use "git add" to track)

```
---

## Aula 8 – Branches: introdução

Uma **branch** é um ponteiro móvel para um commit. Criar uma branch não copia os arquivos do projeto, por isso é uma operação rápida e barata.

- A cada novo commit, a branch atual avança para ele.
- O **HEAD** indica onde você está, normalmente apontando para a branch atual.
- A branch principal costuma se chamar `main` (ou `master`, em repositórios mais antigos).

**Para que serve:** desenvolver funcionalidades, corrigir bugs e fazer testes de forma isolada, sem afetar a branch principal.

```text
          D---E   feature
         /
A---B---C---F     main
```

## Aula 9 – Gerenciamento básico de branches

| Ação | Comando |
|------|---------|
| Listar branches locais | `git branch` |
| Listar locais e remotas | `git branch -a` |
| Ver o último commit de cada branch | `git branch -v` |
| Criar uma branch | `git branch feature` |
| Trocar de branch | `git switch feature` |
| Criar e já trocar | `git switch -c feature` |
| Renomear a branch atual | `git branch -m novo-nome` |
| Listar branches já mescladas na atual | `git branch --merged` |
| Listar branches ainda não mescladas | `git branch --no-merged` |
| Excluir uma branch já mesclada | `git branch -d feature` |
| Forçar a exclusão | `git branch -D feature` |
| Enviar ao remoto e configurar o upstream | `git push -u origin feature` |
| Excluir a branch no remoto | `git push origin --delete feature` |

> `git checkout feature` e `git checkout -b feature` são as formas antigas de `git switch` e continuam funcionando.

> `git branch -D` exclui a branch mesmo com commits não mesclados. Confira antes com `git branch --no-merged`.

## Aula 10 – Merge

O **merge** integra o histórico de uma branch em outra. Execute o comando a partir da branch que vai **receber** as alterações:

```bash
git switch main
git merge feature
```

### Tipos de merge

**Fast-forward:** a `main` não teve commits novos desde a criação da branch. O Git apenas avança o ponteiro, sem criar um commit de merge.

```text
Antes:   A---B (main)---C---D (feature)
Depois:  A---B---C---D (main, feature)
```

**Three-way merge:** as duas branches avançaram. O Git compara as duas pontas com o ancestral comum e cria um **commit de merge**, com dois pais.

```text
          D---E       feature
         /     \
A---B---C---F---M     main
```

Para criar um commit de merge mesmo quando o fast-forward é possível:

```bash
git merge --no-ff feature
```

### Resolvendo conflitos

Conflitos ocorrem quando as duas branches alteram o mesmo trecho de um arquivo. O Git marca o ponto:

```text
<<<<<<< HEAD
conteúdo da branch atual
=======
conteúdo da branch feature
>>>>>>> feature
```

1. Veja os arquivos em conflito com `git status`.
2. Edite cada arquivo, escolha o conteúdo final e remova os marcadores.
3. Adicione e conclua:

```bash
git add arquivo.txt
git commit
```

Para desistir e voltar ao estado anterior:

```bash
git merge --abort
```

## Aula 11 – Rebase

O **rebase** reaplica os commits de uma branch sobre uma nova base, deixando o histórico **linear**, sem commit de merge.

```bash
git switch feature
git rebase main
```

```text
Antes:
          D---E       feature
         /
A---B---C---F         main

Depois:
              D'---E' feature
             /
A---B---C---F         main
```

`D'` e `E'` são commits **novos**, com hashes diferentes dos originais. Depois do rebase, a `main` pode receber a branch por fast-forward:

```bash
git switch main
git merge feature
```

### Conflitos no rebase

Os commits são reaplicados um a um, então pode haver conflito em mais de um deles.

```bash
git add arquivo.txt
git rebase --continue   # segue para o próximo commit
git rebase --skip       # descarta o commit atual
git rebase --abort      # cancela e volta ao estado inicial
```

### Rebase interativo

Permite reorganizar os commits antes de compartilhá-los:

```bash
git rebase -i HEAD~3
```

| Opção | Efeito |
|-------|--------|
| `pick` | Mantém o commit |
| `reword` | Altera a mensagem |
| `edit` | Pausa para alterar o commit |
| `squash` | Une ao commit anterior e combina as mensagens |
| `fixup` | Une ao commit anterior e descarta a mensagem |
| `drop` | Remove o commit |

> **Regra de ouro:** não faça rebase de commits já compartilhados e usados por outras pessoas, porque ele reescreve o histórico. Se precisar atualizar a sua própria branch no remoto, prefira `git push --force-with-lease` a `git push --force`.

## Aula 12 – Cherry-pick

O **cherry-pick** aplica as alterações de commits específicos na branch atual, sem trazer a branch inteira. O resultado é um commit novo, com outro hash.

```bash
git log --oneline feature   # localizar o hash do commit
git switch main
git cherry-pick a1b2c3d
```

```text
          D---E---G   feature
         /
A---B---C---F---E'    main   (somente o commit E foi aplicado)
```

| Ação | Comando |
|------|---------|
| Aplicar vários commits | `git cherry-pick hash1 hash2` |
| Aplicar um intervalo, **sem** incluir o hash1 | `git cherry-pick hash1..hash3` |
| Aplicar um intervalo, incluindo o hash1 | `git cherry-pick hash1^..hash3` |
| Aplicar sem criar o commit | `git cherry-pick -n hash` |
| Registrar o hash de origem na mensagem | `git cherry-pick -x hash` |
| Continuar após resolver um conflito | `git cherry-pick --continue` |
| Cancelar | `git cherry-pick --abort` |

**Uso típico:** levar uma correção urgente (hotfix) para uma branch de release sem incluir o restante do desenvolvimento.

> Evite o uso em excesso: a mesma alteração passa a existir em commits diferentes, o que dificulta a leitura do histórico.

---

## Quando usar cada um

| | Merge | Rebase | Cherry-pick |
|---|-------|--------|-------------|
| **O que faz** | Une duas branches | Reaplica commits sobre outra base | Copia commits específicos |
| **Histórico** | Preserva as ramificações | Fica linear | Duplica a alteração em outro commit |
| **Reescreve commits existentes?** | Não | Sim | Não |
| **Indicado para** | Integrar branches compartilhadas | Atualizar e limpar uma branch local | Hotfixes e correções pontuais |

## Referências

- [Pro Git (português)](https://git-scm.com/book/pt-br/v2)
- [Documentação oficial do Git](https://git-scm.com/docs)

## 📅 30/12/2026

### Aula 13 – Git tag

Tag é um nome fixo que aponta para um commit específico. Serve para marcar versões (`v1.0.0`). Diferente da branch, ela não avança com novos commits.

| Tipo | O que guarda | Quando usar |
|---|---|---|
| Leve | Só o nome e o commit | Marcação pessoal ou temporária |
| Anotada (`-a`) | Autor, data e mensagem | Releases (recomendada) |

**Exemplo**

```bash
# Criar tag anotada no commit atual
git tag -a v1.0.0 -m "Primeira versão estável"

# Criar tag em um commit antigo
git tag -a v0.9.0 a1b2c3d -m "Versão beta"

# Listar e ver detalhes
git tag
git show v1.0.0

# Enviar ao remoto (o git push comum não envia tags novas)
git push origin v1.0.0     # uma tag
git push origin --tags     # todas

# Apagar
git tag -d v1.0.0                  # local
git push origin --delete v1.0.0    # remoto
```

> **Versionamento semântico:** em `v1.4.2`, 1 = mudança incompatível, 4 = nova funcionalidade, 2 = correção.

---

### Aula 14 – Repositório local e remoto: introdução

- **Local:** fica na sua máquina, com o histórico completo. Commits funcionam sem internet.
- **Remoto:** fica em um servidor (GitHub, GitLab, Bitbucket). Serve para compartilhar o código e manter uma cópia fora da máquina.
- **`origin`:** nome padrão dado ao remoto principal.

```text
Diretório de trabalho --git add--> Staging --git commit--> Repo local --git push--> Repo remoto
                                                           Repo local <--git fetch-- Repo remoto
Diretório de trabalho <------------- git pull (fetch + integração) ------------- Repo remoto
```

| Comando | Função |
|---|---|
| `git clone` | Copia um repositório remoto para a máquina |
| `git push` | Envia commits locais ao remoto |
| `git fetch` | Baixa as novidades sem alterar seus arquivos |
| `git pull` | Baixa e integra as novidades na branch atual |

**Exemplo**

```bash
git remote -v
# origin  git@github.com:usuario/projeto.git (fetch)
# origin  git@github.com:usuario/projeto.git (push)
```

---

### Aula 15 – Criando seu repositório no GitHub

1. Acesse o GitHub e clique em **+ > New repository**.
2. Informe o nome, por exemplo `meu-projeto`.
3. Escolha **Public** (todos veem) ou **Private** (só convidados).
4. Se você **já tem um projeto local**, não marque README, `.gitignore` nem licença. Isso evita históricos divergentes no primeiro push.
5. Clique em **Create repository**.

**Autenticação:** o GitHub não aceita a senha da conta no `git push`. Use chave SSH ou um Personal Access Token (HTTPS).

**Exemplo: configurar a chave SSH**

```bash
# Gerar a chave
ssh-keygen -t ed25519 -C "seu-email@exemplo.com"

# Exibir a chave pública
cat ~/.ssh/id_ed25519.pub
# Copie e cole em: GitHub > Settings > SSH and GPG keys > New SSH key

# Testar
ssh -T git@github.com
# Hi usuario! You've successfully authenticated...
```

> Compartilhe somente o arquivo `.pub`. A chave privada (`id_ed25519`) nunca sai da sua máquina.

---

### Aula 16 – Adicionando seu repositório local no GitHub

Conecta um projeto que já existe na sua máquina ao repositório vazio criado na aula 15.

**Exemplo**

```bash
cd meu-projeto

# Se ainda não for um repositório Git
git init
git add .
git commit -m "Primeiro commit"

# Renomear a branch atual para main
git branch -M main

# Vincular ao GitHub
git remote add origin git@github.com:usuario/meu-projeto.git

# Enviar e associar a branch local à remota
git push -u origin main
```

O `-u` só é necessário no primeiro envio da branch. Depois, basta `git push` ou `git pull`.

**Erros comuns**

| Erro | Solução |
|---|---|
| `remote origin already exists` | `git remote set-url origin <url>` |
| `Permission denied (publickey)` | Cadastrar a chave SSH no GitHub (aula 15) |
| `src refspec main does not match any` | Fazer um commit antes ou conferir o nome da branch |

> Antes do `git add .`, coloque senhas, `.env` e chaves no `.gitignore`.

---

### Aula 17 – Trabalhando com repositório remoto

Rotina: atualizar, criar branch, commitar, enviar e abrir um Pull Request.

**Exemplo**

```bash
# 1. Obter o projeto (só na primeira vez)
git clone git@github.com:usuario/meu-projeto.git
cd meu-projeto

# 2. Atualizar a main
git switch main
git pull

# 3. Criar uma branch para a tarefa
git switch -c feature/backup

# 4. Alterar, commitar e enviar
git add backup.sh
git commit -m "Adiciona script de backup"
git push -u origin feature/backup

# 5. Abrir o Pull Request no GitHub e fazer o merge

# 6. Limpar depois do merge
git switch main
git pull
git branch -d feature/backup
git push origin --delete feature/backup
```

**Ver as novidades antes de integrar**

```bash
git fetch
git log --oneline main..origin/main   # commits que faltam na sua main
git pull
```

> **Push rejeitado (`fetch first` / `non-fast-forward`):** o remoto tem commits que você não tem. Rode `git pull` e depois `git push`. Evite `--force` em branch compartilhada, pois pode apagar o trabalho de outras pessoas.

---

### Aula 18 – Lidando com conflito

O conflito ocorre quando duas branches alteram o mesmo trecho de um arquivo, ou quando uma edita o arquivo e a outra o apaga. O Git pausa a integração e deixa a decisão com você.

**Exemplo**

A `main` mudou a porta para 8080 e a `feature/porta` mudou para 9090:

```bash
git switch main
git merge feature/porta
# CONFLICT (content): Merge conflict in app.conf
# Automatic merge failed; fix conflicts and then commit the result.
```

O arquivo fica assim:

```text
<<<<<<< HEAD
porta=8080
=======
porta=9090
>>>>>>> feature/porta
```

- Entre `<<<<<<< HEAD` e `=======`: versão da branch atual (`main`).
- Entre `=======` e `>>>>>>>`: versão da branch que está entrando.

**Como resolver**

```bash
# 1. Ver os arquivos em conflito
git status

# 2. Editar o arquivo: manter o conteúdo correto e apagar os marcadores
#    Resultado: porta=9090

# 3. Marcar como resolvido e concluir
git add app.conf
git commit -m "Resolve conflito de porta"

# 4. Enviar
git push
```

**Atalhos**

```bash
git merge --abort                # desiste e volta ao estado anterior
git checkout --ours app.conf     # fica com a versão da branch atual
git checkout --theirs app.conf   # fica com a versão que está entrando
```

Depois de `--ours` ou `--theirs`, ainda é preciso `git add` e `git commit`.

> **Para reduzir conflitos:** faça `git pull` com frequência, use branches curtas e commits pequenos.

---

## Resumo rápido

| Aula | Comando principal |
|---|---|
| 13 – Tag | `git tag -a v1.0.0 -m "mensagem"` |
| 14 – Local e remoto | `git remote -v` |
| 15 – Criar no GitHub | `ssh -T git@github.com` |
| 16 – Vincular o local | `git remote add origin <url>` e `git push -u origin main` |
| 17 – Trabalho remoto | `git pull`, `git switch -c <branch>`, `git push` |
| 18 – Conflito | Editar, `git add`, `git commit` |





















