# 🧑‍🍳 Git e GitHub: o caderno de receitas que nunca esquece

> **A ideia:** seu projeto é um caderno de receitas. O **Git** guarda cada versão do caderno. O **GitHub** é a estante online onde ele fica compartilhado.
>
> Os exemplos formam **uma história contínua**: rode na ordem, da Aula 4 à 20, e você terá um repositório completo.

| Dia | Aulas | Tema |
|---|---|---|
| 28/12/2026 | 1 a 6 | Fundamentos |
| 29/12/2026 | 7 a 12 | Branches e histórico |
| 30/12/2026 | 13 a 18 | Tags, GitHub e conflitos |
| 31/12/2026 | 19 e 20 | Fetch e log |

---

## 📅 28/12/2026

### Aula 1 – Introdução do Módulo

🎯 **O que é:** a visão geral. Git e GitHub **não são a mesma coisa**.

🍰 **Na cozinha:** Git é o caderno com histórico, na sua casa. GitHub é a estante pública onde outros cozinheiros leem e colaboram.

| Git | GitHub |
|---|---|
| Programa instalado na máquina | Serviço na internet |
| Funciona offline | Precisa de conexão |
| Controla versões | Hospeda repositórios e facilita a colaboração |

💡 **Exemplo:** você salva versões no avião, sem internet (Git), e publica ao pousar (GitHub).

### Aula 2 – Introdução ao Git

🎯 **O que é:** um sistema de controle de versão **distribuído**: cada clone normal tem o histórico completo.

🍰 **Na cozinha:** adeus `bolo_final.txt`, `bolo_final_v2.txt` e `bolo_agora_vai.txt`. É um arquivo só, com todas as versões guardadas.

💡 **Exemplo:** o caminho de uma mudança.

```text
Diretório de trabalho  --git add-->  Staging  --git commit-->  Repositório
      (bancada)                      (bandeja)                  (caderno)
```

### Aula 3 – Como instalar o Git na sua máquina

🎯 **O que é:** colocar o Git no computador e conferir a versão.

🍰 **Na cozinha:** comprar o fogão antes de cozinhar.

💡 **Exemplo:** use só a linha do seu sistema.

```console
$ sudo dnf install git          # AlmaLinux, RHEL, Fedora
$ sudo apt install git          # Debian, Ubuntu
$ brew install git              # macOS (com Homebrew)
$ winget install Git.Git        # Windows

$ git --version                 # confere a instalação
```

### Aula 4 – Configuração Inicial e Primeiro Repositório Git

🎯 **O que é:** dizer ao Git quem você é e transformar uma pasta em repositório.

🍰 **Na cozinha:** escrever seu nome na capa e abrir o caderno na primeira página.

💡 **Exemplo:**

```bash
git config --global user.name "Seu Nome"
git config --global user.email "voce@exemplo.com"
git config --global init.defaultBranch main

mkdir receitas
cd receitas
git init
```

> 🔎 O `git init` cria a pasta oculta `.git`, onde mora todo o histórico. Apagou a `.git`, apagou o histórico local.

### Aula 5 – Gerenciamento de Arquivos

🎯 **O que é:** acompanhar os arquivos e escolher o que entra na próxima versão.

🍰 **Na cozinha:** o `git add` põe o prato na bandeja. Ele ainda não foi servido.

💡 **Exemplo:**

```bash
echo "acucar: 1 xicara" > bolo.txt
git status              # bolo.txt aparece como "untracked"
git add bolo.txt
git status              # agora está pronto para o commit
```

| Quero... | Comando |
|---|---|
| Ver o que mudou | `git diff` |
| Tirar da bandeja, mantendo a mudança | `git restore --staged arquivo` |
| ⚠️ Descartar a mudança ainda não preparada | `git restore arquivo` |
| Renomear | `git mv antigo novo` |
| Remover | `git rm arquivo` |

### Aula 6 – Gerenciamento de Commits

🎯 **O que é:** o commit é uma **foto do projeto**, com autor, data, mensagem e um código único (hash).

🍰 **Na cozinha:** tirar a foto do prato e colar no caderno com uma legenda.

💡 **Exemplo:**

```bash
git commit -m "Adiciona receita de bolo"

echo "farinha: 2 xicaras" >> bolo.txt
git add bolo.txt
git commit -m "Adiciona farinha"
git commit --amend -m "Adiciona farinha ao bolo"   # corrige a última legenda
```

| Quero... | Comando |
|---|---|
| Anular um commit criando outro (seguro) | `git revert <hash>` |
| Desfazer o último commit e manter tudo preparado | `git reset --soft HEAD~1` |
| ⚠️ Desfazer o último commit e **perder** as mudanças | `git reset --hard HEAD~1` |

> 🔎 `--amend` e `reset` reescrevem o histórico. Em commits já compartilhados, prefira `revert`.

---

## 📅 29/12/2026

### Aula 7 – Ignorando arquivos com .gitignore

🎯 **O que é:** a lista do que o Git deve fingir que não viu: senhas, logs, arquivos temporários.

🍰 **Na cozinha:** a lista do que não vai para o caderno, como a casca do ovo e a senha do cofre.

💡 **Exemplo:**

```bash
echo "SENHA=123" > .env
printf ".env\n*.log\nnode_modules/\n" > .gitignore
git status              # o .env não aparece
git add .gitignore
git commit -m "Adiciona gitignore"
```

> 🔎 O `.gitignore` só vale para arquivos **ainda não rastreados**. Se já entrou, use `git rm --cached arquivo`. Se era uma senha já publicada, troque a senha: ela continua no histórico.

### Aula 8 – Branches: introdução

🎯 **O que é:** uma linha paralela de desenvolvimento. Tecnicamente, é só um ponteiro leve para um commit.

🍰 **Na cozinha:** uma cozinha de testes. Se o bolo de pimenta der errado, o cardápio oficial segue intacto.

💡 **Exemplo:**

```text
main        A---B---C
                     \
cobertura             D---E
```

### Aula 9 – Gerenciamento básico de branches

🎯 **O que é:** criar, listar, trocar, renomear e apagar branches.

🍰 **Na cozinha:** abrir, visitar e fechar cozinhas de teste.

💡 **Exemplo:**

```bash
git switch -c cobertura         # cria e entra
echo "chocolate" > cobertura.txt
git add cobertura.txt
git commit -m "Adiciona cobertura"
git branch                      # lista; o * marca onde você está
git switch main                 # volta para a principal
```

| Quero... | Comando |
|---|---|
| Renomear a branch atual | `git branch -m novo-nome` |
| Apagar uma branch já mesclada | `git branch -d nome` |
| ⚠️ Apagar mesmo sem mesclar | `git branch -D nome` |

> 🔎 Em materiais mais antigos você verá `git checkout -b nome`, que equivale a `git switch -c nome`.

### Aula 10 – Merge

🎯 **O que é:** juntar o trabalho de uma branch em outra.

🍰 **Na cozinha:** a cobertura foi aprovada e entra no cardápio oficial.

💡 **Exemplo:** vá para a branch que vai **receber** as mudanças.

```bash
git switch main
git merge cobertura
git branch -d cobertura
```

> 🔎 Se a `main` não andou, o Git só avança o ponteiro (**fast-forward**). Se as duas andaram, ele cria um **commit de merge**.

### Aula 11 – Rebase

🎯 **O que é:** reaplicar seus commits em cima da versão mais nova de outra branch, deixando o histórico em linha reta.

🍰 **Na cozinha:** o cardápio mudou enquanto você testava. Você refaz seu teste partindo do cardápio novo.

```text
Antes:   A---B---C  main          Depois:   A---B---C  main
              \                                      \
               D  recheio                             D'  recheio
```

💡 **Exemplo:**

```bash
git switch -c recheio
echo "morango" > recheio.txt
git add recheio.txt
git commit -m "Adiciona recheio"

git switch main
echo "forno: 180 graus" > dicas.txt
git add dicas.txt
git commit -m "Adiciona dicas"

git switch recheio
git rebase main                 # recheio passa a sair da main atual
git switch main
git merge recheio               # fast-forward, em linha reta
```

> ⚠️ **Regra de ouro:** não faça rebase de commits que outras pessoas já estão usando. Ele troca os hashes (o `D` vira `D'`).

| Merge | Rebase |
|---|---|
| Preserva o histórico como aconteceu | Deixa o histórico linear |
| Seguro em branch compartilhada | Melhor na sua branch local |

### Aula 12 – Cherry-pick

🎯 **O que é:** copiar **um commit específico** de outra branch, sem trazer o resto.

🍰 **Na cozinha:** pegar só a cereja do bolo do vizinho.

💡 **Exemplo:** a branch `testes` tem duas ideias, mas só a primeira presta.

```bash
git switch -c testes
echo "cereja" > cereja.txt
git add cereja.txt
git commit -m "Adiciona cereja"
echo "pimenta" > pimenta.txt
git add pimenta.txt
git commit -m "Adiciona pimenta"

git switch main
git cherry-pick testes~1        # o penúltimo commit; um hash também serve
ls                              # tem cereja.txt, não tem pimenta.txt
```

---

## 📅 30/12/2026

### Aula 13 – Git tag

🎯 **O que é:** uma etiqueta fixa em um commit, normalmente para marcar versões.

🍰 **Na cozinha:** o selo "1ª edição" na capa do livro. A branch anda, a tag fica parada.

💡 **Exemplo:**

```bash
git tag -a v1.0.0 -m "Primeira edicao"
git tag                         # lista as tags
git show v1.0.0                 # mostra os detalhes
```

> 🔎 O padrão `v1.0.0` é **MAIOR.MENOR.CORREÇÃO**: quebra compatibilidade, novidade, conserto.

### Aula 14 – Repositório local e remoto: introdução

🎯 **O que é:** o **local** fica na sua máquina; o **remoto** fica em um servidor e serve de ponto de encontro.

🍰 **Na cozinha:** seu caderno em casa e a cópia na estante. Eles só se atualizam **quando você manda**.

💡 **Exemplo:**

```text
              git push  ------------>
Seu PC (local)                         GitHub (remoto = origin)
              <------------  git fetch / git pull
```

> 🔎 `origin` é só o apelido padrão do remoto.

### Aula 15 – Criando seu repositório no GitHub

🎯 **O que é:** reservar o espaço online do projeto.

🍰 **Na cozinha:** alugar uma prateleira vazia com o seu nome.

💡 **Exemplo:**

1. No GitHub, clique em **+** e depois em **New repository**.
2. Nome: `receitas`.
3. Escolha **Public** ou **Private**.
4. **Não** adicione README, .gitignore nem licença: você já tem um repositório local.
5. Clique em **Create repository**.

> 🔎 No terminal, o GitHub não aceita a senha da conta. Use **chave SSH** ou **token de acesso pessoal**.

### Aula 16 – Adicionando seu repositório local no GitHub

🎯 **O que é:** ligar o local ao remoto e fazer o primeiro envio.

🍰 **Na cozinha:** anotar o endereço da estante e levar o caderno até lá.

💡 **Exemplo:** troque `SEU-USUARIO` pelo seu.

```bash
git remote add origin git@github.com:SEU-USUARIO/receitas.git
git remote -v                   # confere o endereço
git push -u origin main         # -u memoriza o destino
git push origin v1.0.0          # tags não vão no push comum
```

### Aula 17 – Trabalhando com repositório remoto

🎯 **O que é:** o dia a dia: baixar novidades, trabalhar e enviar.

🍰 **Na cozinha:** antes de cozinhar, veja se alguém mexeu na receita. Depois, devolva o caderno atualizado.

💡 **Exemplo:**

```bash
git pull                        # 1. traz as novidades
echo "servir gelado" >> dicas.txt
git add dicas.txt
git commit -m "Atualiza dicas"  # 2. registra seu trabalho
git push                        # 3. envia
```

> 🔎 Em outra máquina, comece com `git clone git@github.com:SEU-USUARIO/receitas.git`.

### Aula 18 – Lidando com conflito

🎯 **O que é:** duas versões mudaram **o mesmo trecho** e o Git pede que você decida.

🍰 **Na cozinha:** um chef escreveu "2 xícaras", o outro escreveu "meia". O Git não prova bolo: quem escolhe é você.

💡 **Exemplo:** vamos provocar um conflito.

```bash
git switch -c mais-doce
echo "acucar: 2 xicaras" > bolo.txt
git commit -am "Aumenta o acucar"

git switch main
echo "acucar: meia xicara" > bolo.txt
git commit -am "Reduz o acucar"

git merge mais-doce             # CONFLICT: é o esperado
```

O arquivo fica assim:

```text
<<<<<<< HEAD
acucar: meia xicara
=======
acucar: 2 xicaras
>>>>>>> mais-doce
```

De `<<<<<<<` até `=======` está a sua branch atual; dali até `>>>>>>>`, a que está chegando. Deixe o texto final, **sem os marcadores**, e conclua:

```bash
echo "acucar: 1 xicara e meia" > bolo.txt
git add bolo.txt
git commit -m "Resolve conflito do acucar"
git push
```

> 🔎 Se bater o pânico no meio do caminho: `git merge --abort` cancela o merge.

---

## 📅 31/12/2026

### Aula 19 – Git fetch

🎯 **O que é:** baixa as novidades do remoto **sem mexer** nos seus arquivos nem na sua branch.

🍰 **Na cozinha:** espiar o que mudou na estante antes de alterar o seu caderno.

💡 **Exemplo:** edite um arquivo pelo site do GitHub e depois rode:

```bash
git fetch origin
git log main..origin/main --oneline   # o que há lá e não aqui
git diff main origin/main             # compara os conteúdos
git merge origin/main                 # gostou? incorpore
```

> 🔎 Por padrão, **`git pull` = `git fetch` + integração** (merge, ou rebase se configurado).

### Aula 20 – Git log

🎯 **O que é:** o histórico de commits: quem, quando, o quê.

🍰 **Na cozinha:** folhear o caderno e ver quando o bolo ganhou cobertura.

💡 **Exemplo:**

```bash
git --no-pager log --oneline --graph --all   # o mapa das branches
git --no-pager log -3                        # os 3 últimos commits
git --no-pager log -p -- bolo.txt            # as mudanças de um arquivo
git --no-pager log --author="Seu Nome" --since="1 week ago"
git --no-pager log --grep="acucar"           # busca na mensagem
```

> 🔎 O `--no-pager` imprime tudo direto na tela. Sem ele, o log pode abrir em um paginador: saia com `q`.

---

## 🧾 Cola rápida

| Situação | Comando |
|---|---|
| Começar um repositório | `git init` |
| Ver o estado atual | `git status` |
| Preparar e salvar | `git add arquivo` e `git commit -m "msg"` |
| Criar uma branch e entrar nela | `git switch -c nome` |
| Juntar uma branch | `git merge nome` |
| Alinhar com a main | `git rebase main` |
| Copiar um commit | `git cherry-pick <hash>` |
| Marcar uma versão | `git tag -a v1.0.0 -m "msg"` |
| Espiar o remoto | `git fetch` |
| Baixar e integrar | `git pull` |
| Enviar | `git push` |
| Ver o histórico | `git log --oneline --graph --all` |