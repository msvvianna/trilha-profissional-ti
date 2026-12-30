# Trilha IA — AI Platform Engineer → AI Engineer/FDE

Diário de estudos da trilha, recomeçada do zero em 26/12/2026.

- **Fase 1: AI Platform Engineer** — 26/12/2026 → 19/08/2027
- **Fase 2: AI Engineer + FDE** — 20/08/2027 → 11/05/2028
- **Ritmo:** 1h30 por dia, 7 dias por semana · Inglês: 30 min por dia
- **Certificações:** CKA (03/2027) · AWS SAA (06/2027) · AWS MLA (08/2027) · AWS GenAI Developer (01/2028)

## Progresso

| Aula | Data | Python | Kubernetes | Status |
|---|---|---|---|---|
| 01 | 26/12/2026 | `print`, variáveis, tipos, `type()`, f-string | Pods: run, get, describe, logs, exec, YAML, apply, delete | ✅ |
| 02 | 27/12/2026 | `input()`, conversão de tipos, traceback | Deployments: autocura, scale, rolling update, rollback, ImagePullBackOff | ✅ |
| 03 | — | Comparações e `if/elif/else` | Services: ClusterIP e NodePort | ⏳ |

---

## 📅 28/12/2026

### Aula 01 — Preparação do ambiente

```bash
cd ~/trilha-profissional-ti-2026/22-trilha-ia
rm -rf .venv && python3 -m venv .venv
source .venv/bin/activate
mkdir -p aula01
```

| Comando | O que faz |
|---|---|
| `rm -rf .venv` | Apaga o venv antigo: ele guarda o caminho da pasta e quebra quando a pasta é renomeada (`10_trilha-ia` → `22-trilha-ia`) |
| `python3 -m venv .venv` | Cria um ambiente Python isolado para o projeto |
| `source .venv/bin/activate` | Ativa o venv (o prompt passa a mostrar `(.venv)`) |

### Parte 1: Python — variáveis e tipos

**`print`: mostra na tela**
```python
print("Olá, Marcos")
print(10 + 5)
```

**Variável: uma caixa com nome que guarda um valor**
```python
nome = "cp1"
memoria = 4
```
O `=` significa "guarde em", não "igual". `memoria = 4` = "guarde 4 na caixa memoria".

**Os 4 tipos básicos**

| Tipo | Nome | Exemplo |
|---|---|---|
| `str` | texto (sempre entre aspas) | `"cp1"` |
| `int` | número inteiro | `4` |
| `float` | número com casa decimal | `62.38` |
| `bool` | verdadeiro ou falso | `True` / `False` |

**`type()`: descobre o tipo**
```python
print(type("cp1"))    # <class 'str'>
print(type(4))        # <class 'int'>
print(type(62.38))    # <class 'float'>
print(type(True))     # <class 'bool'>
```

**f-string: mistura texto com variável**
```python
nome = "cp1"
memoria = 4
print(f"O nó {nome} tem {memoria} GB de RAM")
print(f"Com o dobro: {memoria * 2} GB")   # contas também valem dentro das { }
```

**Pegadinhas**
```python
print("4" + "4")   # 44  -> junta textos
print(4 + 4)       # 8   -> soma números
print(type("True"))  # <class 'str'>  -> com aspas é texto
print(type(True))    # <class 'bool'>
```
As aspas transformam qualquer coisa em texto. Tudo que vem de `input()`, de arquivos ou de comandos chega como **texto** e precisa ser convertido (próxima aula).

**Exercícios — `aula01/exercicios.py`**
```python
servidor = "w1"
cpus = 2
disco_gb = 40.5
ativo = True

print(type(servidor))
print(type(cpus))
print(type(disco_gb))
print(type(ativo))

print(f"Servidor {servidor} | {cpus} CPUs | {disco_gb} GB | ativo: {ativo}")

ram_gb = 4
print(f"Com o dobro: {ram_gb * 2} GB")
```

**Saída**
```
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>
Servidor w1 | 2 CPUs | 40.5 GB | ativo: True
Com o dobro: 8 GB
```

### Parte 2: Kubernetes — Pods

**O que é um Pod:** a menor unidade do Kubernetes. Um "envelope" que roda um ou mais containers juntos, com o mesmo IP e o mesmo storage. Na prática, quase sempre 1 container por pod. O Kubernetes nunca roda containers soltos, só pods.

**Comandos**

| Comando | O que faz |
|---|---|
| `kubectl run meu-nginx --image=nginx` | Cria um pod com a imagem nginx |
| `kubectl get pods -o wide` | Lista os pods com nó e IP |
| `kubectl get pod caixa -o wide` | Mostra só o pod pedido (sem precisar de `grep`) |
| `kubectl describe pod meu-nginx` | Detalhes do pod; a seção **Events** conta a história (agendamento, download da imagem, início) — primeiro lugar para olhar quando algo dá errado |
| `kubectl logs meu-nginx` | Logs do container |
| `kubectl exec -it meu-nginx -- bash` | Abre um shell dentro do container |
| `kubectl exec caixa -- ls /` | Executa um comando no container sem entrar no shell |
| `kubectl run teste --image=nginx --dry-run=client -o yaml` | Gera o YAML sem criar nada (truque essencial para a CKA) |
| `kubectl apply -f arquivo.yaml` | Cria ou atualiza o objeto a partir do arquivo |
| `kubectl delete pod caixa web2` | Apaga um ou mais pods |

**Exercícios**
```bash
# 1. Pod busybox dormindo 1 hora
kubectl run caixa --image=busybox -- sleep 3600

# 2. Em qual nó e com qual IP?
kubectl get pod caixa -o wide
#   caixa  1/1  Running  0  15m  10.244.190.71  w1

# 3. Comando dentro do pod sem entrar no shell
kubectl exec caixa -- ls /

# 4. Gerar YAML, criar a partir do arquivo
kubectl run web2 --image=nginx --dry-run=client -o yaml > web2.yaml
cat web2.yaml
kubectl apply -f web2.yaml
kubectl get pod web2

# 5. Limpar
kubectl delete pod caixa web2
```

- O IP `10.244.190.71` está no bloco do **w1** (o Calico reserva uma faixa por nó).
- `kubectl exec caixa -- ls` e `ls /` deram o mesmo resultado porque o diretório de trabalho do busybox já é `/`. Ser explícito evita surpresas.
- `pod/web2 unchanged`: o `apply` compara o arquivo com o cluster e não mexe se nada mudou — **idempotência** (mesmo princípio do Ansible).

**Anatomia do YAML (`web2.yaml`)**
```yaml
apiVersion: v1
kind: Pod
metadata:
  labels:
    run: web2
  name: web2
spec:
  containers:
  - image: nginx
    name: web2
    resources: {}
  dnsPolicy: ClusterFirst
  restartPolicy: Always
status: {}
```

| Linha | Significado |
|---|---|
| `apiVersion: v1` | Versão da API que define o objeto |
| `kind: Pod` | Tipo do objeto (Pod, Deployment, Service...) |
| `metadata` | Identificação do objeto |
| `labels: run: web2` | Etiqueta chave: valor para filtrar e agrupar (usada pelos Services) |
| `name: web2` | Nome do objeto |
| `spec` | **Estado desejado** — o que você quer |
| `containers` / `- image` | Lista de containers (`-` = item da lista) e a imagem |
| `resources: {}` | Limites de CPU/memória (vazio = sem limite) |
| `restartPolicy: Always` | O kubelet reinicia o container se ele morrer |
| `status` | **Estado real** — preenchido pelo Kubernetes |

**Ideia central do Kubernetes:** você declara o `spec` (desejado), o cluster reporta o `status` (real), e os controllers trabalham continuamente para o real ficar igual ao desejado.

---

## 📅 29/12/2026

### Aula 02 - Revisão da Aula 01

| Pergunta | Resposta |
|---|---|
| Diferença entre `"10"` e `10`? | `"10"` é `str` (texto); `10` é `int` (número) |
| Qual comando mostra os Events de um pod? | `kubectl describe pod <nome>` |
| Quem preenche o `status` no YAML? | O Kubernetes |

### Parte 1: Python — `input()` e conversão de tipos

**`input()`: pede um dado ao usuário**
```python
nome = input("Nome do servidor: ")
print(f"Você digitou: {nome}")
```

**Regra de ouro: `input()` sempre devolve texto (`str`)**
```python
ram = input("RAM em GB: ")     # digitou 4
print(type(ram))               # <class 'str'>
print(ram * 2)                 # 44  -> repetiu o texto
```

**Conversão de tipos**

| Função | Converte para | Exemplo |
|---|---|---|
| `int()` | inteiro | `int("4")` → `4` |
| `float()` | decimal | `float("40.5")` → `40.5` |
| `str()` | texto | `str(4)` → `"4"` |

```python
ram = int(input("RAM em GB: "))   # lê de dentro para fora: input() pega o texto, int() converte
print(ram * 2)                    # 8
```

**Quando a conversão falha**
```python
int("quatro")   # ValueError
int("40.5")     # ValueError -> para decimal, usar float()
```

**Formatação de casas decimais:** `{valor:.1f}` mostra 1 casa decimal.

**Exercícios — `aula02/exercicios.py`**
```python
nome_servidor = input("Digite o nome do servidor: ")
qtd_cpus = int(input("Digite a quantidade de CPUs: "))

print(f"O servidor {nome_servidor} tem {qtd_cpus} CPUs.")

total_ram = float(input("Digite a quantidade de RAM (em GB): "))
total_ram_usada = float(input("Digite a quantidade de RAM usada (em GB): "))
ram_livre = total_ram - total_ram_usada
print(f"RAM livre: {ram_livre:.1f} GB")
porcentagem_ram_usada = (total_ram_usada / total_ram) * 100
print(f"Porcentagem de RAM usada: {porcentagem_ram_usada:.1f}%")
```

**Saída**
```
Digite o nome do servidor: w1
Digite a quantidade de CPUs: 2
O servidor w1 tem 2 CPUs.
Digite a quantidade de RAM (em GB): 64.0
Digite a quantidade de RAM usada (em GB): 32.7
RAM livre: 31.3 GB
Porcentagem de RAM usada: 51.1%
```

**Teste de erro (digitando `quatro`)**
```
Traceback (most recent call last):
  File ".../22-trilha-ia/aula02/exercicios.py", line 6, in <module>
    total_ram = float(input("Digite a quantidade de RAM (em GB): "))
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: could not convert string to float: 'quatro'
```

**Como ler um traceback:** o Python mostra a **linha** do erro (6), sublinha o trecho com `^^^^` e, na **última linha**, o tipo do erro (`ValueError`) e o motivo. O tratamento com `try/except` vem numa aula futura.

**Boas práticas usadas:** nomes de variáveis que explicam o conteúdo (`qtd_cpus`, `total_ram_usada`); `int()` para contagens e `float()` para medidas que podem ter decimal.

### Parte 2: Kubernetes — Deployments

**Por que não usar pods soltos?** Um pod criado com `kubectl run` não é recriado se morrer ou se o nó cair. O **Deployment** garante a quantidade de réplicas e faz atualizações sem derrubar a aplicação.

**Hierarquia:** Deployment (versões) → ReplicaSet (quantidade) → Pods (containers).

**Comandos**

| Comando | O que faz |
|---|---|
| `kubectl create deployment app --image=nginx:1.27 --replicas=3` | Cria um Deployment com 3 réplicas |
| `kubectl get deploy,rs,pods` | Mostra a hierarquia completa de uma vez |
| `kubectl delete pod <pod-do-app>` | Apaga um pod: o ReplicaSet recria outro na hora (**autocura**) |
| `kubectl scale deployment app --replicas=5` | Muda a quantidade de réplicas |
| `kubectl set image deployment/app nginx=nginx:1.28` | Troca a imagem do container `nginx` (dispara um rolling update) |
| `kubectl rollout status deployment/app` | Acompanha o progresso da atualização |
| `kubectl get rs` | Lista os ReplicaSets: cada versão ganha um novo |
| `kubectl rollout history deployment/app` | Histórico de versões (revisions) |
| `kubectl rollout undo deployment/app` | Volta para a versão anterior |
| `kubectl describe deployment app \| grep Image` | Confirma a imagem em uso |

**Exercícios**

**1. Atualizar para uma imagem que não existe**
```bash
kubectl set image deployment/app nginx=nginx:9.99
kubectl rollout status deployment/app
kubectl get pods
```
```
NAME                   READY   STATUS             RESTARTS   AGE
app-677dd556b5-ld67f   1/1     Running            0          2m21s
app-677dd556b5-sq65b   1/1     Running            0          2m20s
app-677dd556b5-wflxg   1/1     Running            0          2m21s
app-677dd556b5-wpr4d   1/1     Running            0          2m20s
app-786bbc6f44-8t8r9   0/1     ImagePullBackOff   0          75s
app-786bbc6f44-lp9cr   0/1     ImagePullBackOff   0          74s
app-786bbc6f44-vj99j   0/1     ImagePullBackOff   0          75s
```

**Por que 4 antigos + 3 novos = 7?** Estratégia padrão do rolling update:
- **maxUnavailable 25%:** de 5 réplicas, no máximo 1 indisponível (1,25 arredondado para baixo) → 4 antigos de pé.
- **maxSurge 25%:** até 2 pods extras (1,25 arredondado para cima) → 5 + 2 = 7 no total.

O rollout travou sem derrubar a aplicação.

**2. Diagnóstico pelos Events**
```bash
kubectl describe pod app-786bbc6f44-8t8r9
```
```
Normal   Scheduled  113s                default-scheduler  Successfully assigned default/app-786bbc6f44-8t8r9 to w1
Normal   Pulling    32s (x4 over 113s)  kubelet            Pulling image "nginx:9.99"
Warning  Failed     31s (x4 over 112s)  kubelet            Failed to pull image "nginx:9.99": ... not found
Warning  Failed     31s (x4 over 112s)  kubelet            Error: ErrImagePull
Normal   BackOff    1s (x6 over 111s)   kubelet            Back-off pulling image "nginx:9.99"
Warning  Failed     1s (x6 over 111s)   kubelet            Error: ImagePullBackOff
```
Sequência: `Pulling` → `ErrImagePull` (falhou) → `ImagePullBackOff` (o kubelet espera cada vez mais entre as tentativas). `(x4 over 112s)` = 4 tentativas.

**3. A aplicação continuou no ar?** Sim: 4 pods antigos seguiram `Running`. Aplicação **degradada, mas no ar**.

**4. Rollback**
```bash
kubectl rollout undo deployment/app
kubectl get pods
```
```
NAME                   READY   STATUS    RESTARTS   AGE
app-677dd556b5-ld67f   1/1     Running   0          4m5s
app-677dd556b5-sq65b   1/1     Running   0          4m4s
app-677dd556b5-w59bh   1/1     Running   0          11s
app-677dd556b5-wflxg   1/1     Running   0          4m5s
app-677dd556b5-wpr4d   1/1     Running   0          4m4s
```
O ReplicaSet antigo voltou a ser o ativo e criou 1 pod (`w59bh`) para completar as 5 réplicas.

**5. YAML do Deployment comparado ao do Pod**
```bash
kubectl create deployment api --image=nginx --dry-run=client --replicas=2 -o yaml > api.yaml
cat api.yaml
diff api.yaml web2.yaml
```
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: api
  name: api
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api
  strategy: {}
  template:
    metadata:
      labels:
        app: api
    spec:
      containers:
      - image: nginx
        name: nginx
        resources: {}
status: {}
```

| Seção nova | Para que serve |
|---|---|
| `apiVersion: apps/v1` | Deployment vive no grupo `apps` da API |
| `replicas: 2` | Quantos pods manter |
| `selector.matchLabels` | Como o Deployment encontra os seus pods (label `app: api`) |
| `strategy` | Como atualizar (vazio = RollingUpdate 25%/25%) |
| `template` | Um Pod inteiro dentro do Deployment: o molde de cada réplica |

**Regra que derruba na prova:** os labels de `selector.matchLabels` **precisam bater** com `template.metadata.labels`, senão o Deployment é rejeitado.

### Próxima: Aula 03
- **Python:** comparações e `if/elif/else`.
- **Kubernetes:** Services — ClusterIP e NodePort, para acessar os pods.
