# Trilha IA — AI Platform Engineer → AI Engineer/FDE

Diário de estudos da trilha, recomeçada do zero em 29/12/2026.

- **Fase 1: AI Platform Engineer** — 29/12/2026 → 19/08/2027
- **Fase 2: AI Engineer + FDE** — 20/08/2027 → 11/05/2028
- **Ritmo:** 1h30 por dia, 7 dias por semana · Inglês: 30 min por dia
- **Certificações:** CKA (03/2027) · AWS SAA (06/2027) · AWS MLA (08/2027) · AWS GenAI Developer (01/2028)

## Progresso

| Aula | Data | Python | Kubernetes | Status |
|---|---|---|---|---|
| 01 | 29/12/2026 | `print`, variáveis, tipos, `type()`, f-string | Pods: run, get, describe, logs, exec, YAML, apply, delete | ✅ |
| 02 | 30/12/2026 | `input()`, conversão de tipos, traceback | Deployments: autocura, scale, rolling update, rollback, ImagePullBackOff | ✅ |
| 03 | 31/12/2026 | Comparações, `if/elif/else`, `and`/`or` | Services: ClusterIP, NodePort, EndpointSlices, troubleshooting | ✅ |
| 04 | 01/01/2027 | Laços `for` e `while`, contador, acumulador | ConfigMaps, Secrets, `wait`, `patch`, troubleshooting de rede (Docker × libvirt) | ✅ |
| 05 | — | Listas e dicionários a fundo | Namespaces e Resources (CPU/memória) | ⏳ |

### 📅 29/12/2026

### Aula 01 - Preparação do ambiente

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

## 📅 30/12/2026

### Aula 02 — Revisão da Aula 01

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

## 📅 31/12/2026

### Aula 03 - Revisão da Aula 02

| Pergunta | Resposta |
|---|---|
| O que acontece com `int("40.5")`? | `ValueError: invalid literal for int() with base 10: '40.5'` (para decimal, usar `float()`) |
| Qual comando volta um Deployment para a versão anterior? | `kubectl rollout undo deployment/<nome>` |
| Apagar um pod de um Deployment com 3 réplicas? | O ReplicaSet recria outro automaticamente |

### Parte 1: Python — comparações e `if/elif/else`

**Operadores de comparação** (sempre devolvem `True` ou `False`)

| Operador | Significa | Exemplo | Resultado |
|---|---|---|---|
| `==` | igual | `4 == 4` | `True` |
| `!=` | diferente | `4 != 8` | `True` |
| `>` / `<` | maior / menor | `90 > 80` | `True` |
| `>=` / `<=` | maior ou igual / menor ou igual | `80 >= 80` | `True` |

`=` **guarda** um valor; `==` **compara**.

**`if`: decidir o que fazer**
```python
uso_cpu = 92

if uso_cpu > 90:
    print("ALERTA: CPU alta")
print("Fim da verificação")
```
- O `:` no fim da linha do `if` é obrigatório.
- O **recuo de 4 espaços** marca o que está dentro do `if` (o Python usa recuo no lugar de chaves).
- O último `print` está fora do recuo: roda sempre.

**`if / elif / else`: várias faixas**
```python
uso_cpu = 75

if uso_cpu >= 90:
    print("CRÍTICO")
elif uso_cpu >= 70:
    print("ATENÇÃO")
else:
    print("OK")
```
O Python testa de cima para baixo e para no **primeiro** verdadeiro — a mesma lógica dos triggers do Zabbix.

**Combinar condições**

| Operador | Verdadeiro quando |
|---|---|
| `and` | as duas condições são verdadeiras |
| `or` | pelo menos uma é verdadeira |
| `not` | inverte o resultado |

**Métodos úteis de texto**

| Método | O que faz | Exemplo |
|---|---|---|
| `.strip()` | Remove espaços no começo e no fim | `" Running ".strip()` → `"Running"` |
| `.lower()` | Converte para minúsculas | `"Running".lower()` → `"running"` |

**Exercícios — `aula03/exercicios.py`**
```python
uso_disco = int(input("Digite o uso de disco em %: "))
uso_cpu = int(input("Digite o uso de cpu em %: "))
status_pod = input("Digite o status do pod (ex: Running, Pending, CrashLoopBackOff): ").strip()
cpu = float(input("Digite o uso de CPU em %: "))
memoria = float(input("Digite o uso de memória em %: "))

# 1. Disco
if uso_disco > 80:
    print("Disco quase cheio.")
else:
    print("Disco OK.")

# 2. Classificação de CPU
if uso_cpu >= 90:
    print("CRITICO")
elif uso_cpu >= 70:
    print("ATENÇÃO")
else:
    print("OK")

# 3. Status do pod
if status_pod == "Running":
    print("Pod saudável")
else:
    print(f"Investigar o pod: {status_pod}")

# 4. Decisão de escala
if cpu > 80 and memoria > 80:
    print("Escalar o deployment")
elif cpu > 80 or memoria > 80:
    print("Monitorar")
else:
    print("Tudo normal")
```

**Pontos de atenção**
- **Ordem das condições (ex. 4):** o caso mais restrito (`and`) vem primeiro. Se o `or` viesse antes, o caso "as duas acima de 80" nunca chegaria no `and`.
- **Maiúsculas importam:** `"running" == "Running"` é `False`. Para ignorar: `if status_pod.lower() == "running":`.
- **Testar os limites:** com disco em **80** exato, o resultado é "Disco OK", porque a condição é `> 80`. Em monitoramento, `>` ou `>=` decide se o alerta dispara — sempre testar o valor exato do limite.

### Parte 2: Kubernetes — Services

**O problema:** os IPs dos pods mudam a cada rollout ou recriação.
**A solução:** o **Service** dá um **IP fixo e um nome DNS** a um grupo de pods e distribui as conexões entre eles. Ele encontra os pods **pelos labels** (`selector`).

| Tipo | Acesso | Uso |
|---|---|---|
| **ClusterIP** (padrão) | Só de dentro do cluster | Comunicação entre aplicações |
| **NodePort** | De fora, pela porta 30000–32767 de **qualquer** nó | Lab e testes |
| **LoadBalancer** | IP externo criado pela nuvem | Produção em cloud |

**Comandos**

| Comando | O que faz |
|---|---|
| `kubectl expose deployment app --port=80 --name=app-svc` | Cria um Service ClusterIP apontando para os pods do Deployment `app` |
| `kubectl get svc app-svc` | Mostra o IP fixo (CLUSTER-IP) e a porta |
| `kubectl get endpointslices -l kubernetes.io/service-name=app-svc` | Lista os IPs dos pods por trás do Service |
| `kubectl run teste --image=busybox --rm -it --restart=Never -- wget -qO- app-svc` | Testa o Service pelo nome, de dentro do cluster (`--rm` apaga o pod ao sair) |
| `kubectl expose deployment app --type=NodePort --port=80 --name=app-np` | Cria um NodePort (porta 3xxxx aberta em todos os nós) |
| `kubectl create service clusterip errado --tcp=80:80` | Cria um Service com selector `app: errado` (o próprio nome) |
| `kubectl describe svc errado \| grep Selector` | Mostra o selector do Service |
| `kubectl get pods --show-labels` | Mostra os labels dos pods (para comparar com o selector) |
| `kubectl delete svc app-svc app-np errado` | Apaga os Services |

**DNS do cluster:** o CoreDNS resolve `app-svc` dentro do mesmo namespace. Nome completo: `app-svc.default.svc.cluster.local`.

**Exercícios**

**1. NodePort acessado do PC por qualquer nó**
```bash
curl http://192.168.122.211:31681                     # cp1
curl -s http://192.168.122.2:31681 | grep title       # w1
curl -s http://192.168.122.164:31681 | grep title     # w2
```
```html
<title>Welcome to nginx!</title>
```
**Por que funciona até no cp1, sem pod do app?** O **kube-proxy** roda em todos os nós e abre a porta 31681 em cada um. A requisição que chega num nó sem pod é encaminhada pela rede do Calico até um pod em outro nó. Qualquer nó serve de porta de entrada; em produção, um balanceador externo distribui entre os nós.

**2. Escalar e ver os endpoints mudarem**
```bash
kubectl scale deployment app --replicas=2
kubectl get endpointslices -l kubernetes.io/service-name=app-svc
kubectl get deploy,rs
```
```
NAME            ADDRESSTYPE   PORTS   ENDPOINTS                     AGE
app-svc-pl9w5   IPv4          80      10.244.80.210,10.244.80.209   6m46s

NAME                             DESIRED   CURRENT   READY   AGE
replicaset.apps/app-5b958cb588   0         0         0       3d9h
replicaset.apps/app-677dd556b5   2         2         2       3d9h
replicaset.apps/app-786bbc6f44   0         0         0       3d9h
```
- O Service se atualiza sozinho: só 2 IPs agora, ambos `10.244.80.x` (pods no w2).
- Os 3 ReplicaSets são o histórico de versões da Aula 02; só o `677dd556b5` está ativo.

**3. Troubleshooting: Service sem endpoints**
```bash
kubectl create service clusterip errado --tcp=80:80
kubectl get endpointslices -l kubernetes.io/service-name=errado
kubectl run teste --image=busybox --rm -it --restart=Never -- wget -qO- -T 3 errado
```
```
NAME           ADDRESSTYPE   PORTS     ENDPOINTS   AGE
errado-xkkmn   IPv4          <unset>   <unset>     0s

wget: can't connect to remote host (10.104.45.188): Connection refused
```
- **Endpoints `<unset>`:** o Service existe, mas não tem nenhum pod por trás.
- **Causa:** o selector é `app: errado` e nenhum pod tem esse label.
- **`Connection refused`:** sem endpoints, o kube-proxy recusa a conexão na hora (diferente de timeout).

**Roteiro de troubleshooting de Service:**
1. Service não responde → olhar os **endpoints**.
2. Endpoints vazios → comparar o **selector** do Service (`describe svc`) com os **labels** dos pods (`get pods --show-labels`).
3. Endpoints preenchidos e ainda falha → conferir o **targetPort** (porta em que o container realmente escuta).

**4. YAML de um Service: `port` e `targetPort`**
```bash
kubectl expose deployment app --port=80 --target-port=8080 --dry-run=client -o yaml
```
```yaml
apiVersion: v1
kind: Service
metadata:
  labels:
    app: app
  name: app
spec:
  ports:
  - port: 80
    protocol: TCP
    targetPort: 8080
  selector:
    app: app
status:
  loadBalancer: {}
```

| Campo | Significado |
|---|---|
| `port: 80` | Porta **do Service** — a que os clientes chamam (`app-svc:80`) |
| `targetPort: 8080` | Porta **do container** — para onde o Service encaminha |
| `selector: app: app` | Quais pods recebem o tráfego |

**Bug clássico:** o nginx escuta na **80**; com `targetPort: 8080` o tráfego iria para uma porta sem ninguém escutando. Os endpoints aparecem normalmente, mas a conexão falha.

---

## 📅 01/01/2027

### Aula 04 — Revisão da Aula 03

| Pergunta | Resposta |
|---|---|
| Diferença entre `=` e `==`? | `=` atribui um valor a uma variável; `==` compara dois valores e devolve `True` ou `False` |
| Service sem resposta e endpoints vazios? | O selector do Service não encontra pods com os labels correspondentes |
| O que é o `targetPort`? | A porta em que a aplicação escuta dentro do pod |

### Parte 1: Python — laços `for` e `while`

**Para que serve um laço:** repetir uma ação sem copiar código.

**`for` com uma lista**
```python
nos = ["cp1", "w1", "w2"]

for no in nos:
    print(f"Verificando {no}...")
```
A cada volta, `no` recebe o próximo item. O recuo marca o que se repete.

**`for` com `range()`**

| Código | Gera |
|---|---|
| `range(3)` | 0, 1, 2 (começa em 0 e para **antes** do 3) |
| `range(1, 4)` | 1, 2, 3 |

**`while`: repete enquanto a condição for verdadeira**
```python
tentativas = 1

while tentativas <= 3:
    print(f"Tentando conectar... ({tentativas}/3)")
    tentativas += 1

print("Fim das tentativas")
```
Sem o `tentativas += 1`, a condição nunca fica falsa e o laço roda para sempre (sair com **Ctrl+C**).

**Padrões úteis**

| Padrão | Exemplo | Para quê |
|---|---|---|
| `for` + `if` | classificar cada item da lista | alertas por item |
| Contador | `contador = 0` → `contador += 1` | contar quantos itens atendem a uma condição |
| Acumulador | `total = 0` → `total += valor` | somar valores |
| `x += 1` | o mesmo que `x = x + 1` | atalho |
| `len(lista)` | quantidade de itens | média, limites |
| `sum(lista)` | soma pronta dos itens | atalho do acumulador |

**Exercícios — `aula04/exercicios.py`**
```python
servidores = ["cp1", "w1", "w2", "db01"]
discos = [55, 83, 91, 40, 78]

# 1. Percorrer a lista
for servidor in servidores:
    print(f"Servidor: {servidor}")

# 2. range()
for i in range(5):
    print(f"Backup {i + 1} de 5")

# 3. Classificar e contar
contador = 0
for disco in discos:
    if disco > 80:
        print("ALERTA")
        contador += 1
    else:
        print("OK")
print(f"Total de discos com alerta: {contador}")

# 4. Média
media = sum(discos) / len(discos)
print(f"Média de espaço em disco: {media:.1f}")

# 5. Retry com while
tentativas = 0
resposta = input("A Conexão esta OK? (s/n):")
while resposta.lower() == "n" and tentativas < 2:
    tentativas += 1
    resposta = input("A Conexão esta OK? (s/n):")

print("Conexão OK!") if resposta.lower() == "s" else print("Falhou após 3 tentativas!")
```

**Saída (caminho de falha)**
```
Servidor: cp1
Servidor: w1
Servidor: w2
Servidor: db01
Backup 1 de 5
Backup 2 de 5
Backup 3 de 5
Backup 4 de 5
Backup 5 de 5
OK
ALERTA
ALERTA
OK
OK
Total de discos com alerta: 2
Média de espaço em disco: 69.4
A Conexão esta OK? (s/n):n
A Conexão esta OK? (s/n):n
A Conexão esta OK? (s/n):n
Falhou após 3 tentativas!
```

**Melhorias sugeridas**
- **Ex. 2:** sem conta, com `for i in range(1, 6):`.
- **Ex. 3:** dizer **qual** disco está em alerta: `print(f"{disco}% -> ALERTA")`.
- **Ex. 4:** treinar também o acumulador manual (o padrão aparece quando não há função pronta):
  ```python
  total = 0
  for disco in discos:
      total += disco
  media = total / len(discos)
  ```
- **Ex. 5:** `tentativas = 1` com `< 3` deixa o número do código igual ao da mensagem. Na última linha, preferir um `if/else` normal ou uma condição dentro de um único print:
  ```python
  print("Conexão OK!" if resposta.lower() == "s" else "Falhou após 3 tentativas!")
  ```

### Parte 2: Kubernetes — ConfigMaps e Secrets

**Por quê:** configuração não deve ficar dentro da imagem. A mesma imagem roda em lab, homologação e produção, mudando só a configuração.

| Objeto | Guarda | Exemplo |
|---|---|---|
| **ConfigMap** | Configuração comum | `AMBIENTE=lab`, `LOG_LEVEL=info` |
| **Secret** | Dados sensíveis | usuário, senha, token |

**Comandos**

| Comando | O que faz |
|---|---|
| `kubectl create configmap app-config --from-literal=AMBIENTE=lab --from-literal=LOG_LEVEL=info` | Cria um ConfigMap com duas chaves |
| `kubectl get cm app-config -o yaml` | Mostra o ConfigMap |
| `kubectl edit cm app-config` | Edita no editor |
| `kubectl patch cm app-config -p '{"data":{"LOG_LEVEL":"warn"}}'` | Altera só um campo, sem editor (bom para scripts) |
| `kubectl get cm app-config -o jsonpath='{.data.LOG_LEVEL}'` | Lê um único valor |
| `kubectl create secret generic db-cred --from-literal=senha='...'` | Cria um Secret |
| `kubectl describe secret db-cred` | Mostra só o **tamanho** dos valores (`senha: 13 bytes`), nunca o conteúdo |
| `kubectl get secret db-cred -o jsonpath='{.data.senha}' \| base64 -d` | Decodifica o valor |
| `kubectl wait --for=condition=Ready pod/<pod> --timeout=60s` | Espera o pod ficar pronto antes de seguir |
| `kubectl exec <pod> -- env \| grep LOG_LEVEL` | Lê uma variável de ambiente dentro do container |

**ConfigMap como variáveis de ambiente — `pod-config.yaml`**
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: pod-config
spec:
  containers:
  - name: app
    image: busybox
    imagePullPolicy: IfNotPresent
    command: ["sh", "-c", "env | grep -E 'AMBIENTE|LOG_LEVEL'; sleep 3600"]
    envFrom:
    - configMapRef:
        name: app-config
```
`envFrom` transforma cada chave do ConfigMap numa variável de ambiente.

**Secret como variável — `pod-secret.yaml`**
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: pod-secret
spec:
  containers:
  - name: app
    image: busybox
    imagePullPolicy: IfNotPresent
    command: ["sh", "-c", "echo Senha: $DB_SENHA; sleep 3600"]
    env:
    - name: DB_SENHA
      valueFrom:
        secretKeyRef:
          name: db-cred
          key: senha
```
```
$ kubectl logs pod-secret
Senha: MinhaSenha123
```

⚠️ **Base64 não é criptografia.** Qualquer pessoa com permissão de ler Secrets vê o valor. Em produção: RBAC restrito, ferramentas como o Vault e **Secrets nunca no Git**. E nunca imprimir Secrets em logs (o `echo` acima foi só para o exercício).

**Exercícios**

**1. Mudar o ConfigMap com o pod rodando**
```bash
kubectl patch cm app-config -p '{"data":{"LOG_LEVEL":"warn"}}'
kubectl get cm app-config -o jsonpath='{.data.LOG_LEVEL}'; echo     # warn
kubectl exec pod-config -- env | grep LOG_LEVEL                     # continua o valor antigo

kubectl delete pod pod-config && kubectl apply -f pod-config.yaml
kubectl wait --for=condition=Ready pod/pod-config --timeout=60s
kubectl exec pod-config -- env | grep LOG_LEVEL
```
```
pod/pod-config condition met
LOG_LEVEL=warn
```
**Conclusão:** variáveis de ambiente são lidas **só quando o container inicia**. Para aplicar a mudança, recriar os pods — num Deployment: `kubectl rollout restart deployment/<nome>`. Exceção: ConfigMap montado como **arquivo** (volume) é atualizado pelo kubelet em ~1 minuto, mas a aplicação precisa reler o arquivo.

**2. Secret como variável:** ver `pod-secret.yaml` acima.

**3. YAML de ConfigMap × Secret**
```bash
kubectl create configmap teste --from-literal=chave=valor --dry-run=client -o yaml
kubectl get secret db-cred -o yaml
```
```yaml
apiVersion: v1
data:
  chave: valor
kind: ConfigMap
metadata:
  name: teste
---
apiVersion: v1
data:
  senha: TWluaGFTZW5oYTEyMw==
kind: Secret
metadata:
  name: db-cred
  namespace: default
type: Opaque
```

| | ConfigMap | Secret |
|---|---|---|
| Valores em `data` | Texto legível | Base64 |
| `type` | Não tem | `Opaque` (genérico; há também `kubernetes.io/tls`, `kubernetes.io/dockerconfigjson`) |
| Escrever em texto puro no YAML | Direto em `data` | Usar `stringData` (o Kubernetes converte para base64) |

**4. Limpeza**
```bash
kubectl delete pod pod-config pod-secret
kubectl delete cm app-config
kubectl delete secret db-cred
```

**Leitura da coluna RESTARTS:** o `pod-config` mostrava `RESTARTS: 2` com 145 minutos de idade. O `sleep 3600` termina a cada hora, o container sai e o `restartPolicy: Always` reinicia.

### Troubleshooting do dia

**1. Container não encontrado**
```
error: unable to upgrade connection: container not found ("app")
```
O pod existe, mas o container não está rodando. Roteiro: `kubectl get pod` (STATUS e RESTARTS) → `kubectl describe pod` (Events) → `kubectl logs`.

**2. `ImagePullBackOff` por falta de rede**

| | Aula 02 (`nginx:9.99`) | Aula 04 (`busybox`) |
|---|---|---|
| Mensagem | `not found` | `dial tcp ...:443: i/o timeout` |
| Significado | O registry respondeu: a imagem não existe | Não conseguiu nem conectar no registry |
| Causa | Tag errada | Rede: o nó sem acesso à internet |

**Por que tentou baixar se a imagem já estava no nó?** Imagem sem tag ou com `:latest` tem `imagePullPolicy: Always` por padrão. Com tag fixa (`busybox:1.37`), o padrão é `IfNotPresent`. **Boa prática: nunca usar `latest` em produção.**

**3. Diagnóstico da rede das VMs**
```bash
ping -c 2 8.8.8.8                                    # PC: OK
for h in cp1 w1 w2; do ssh marcos@$h "ping -c 1 -W 2 8.8.8.8 | grep loss"; done   # VMs: 100% de perda
sudo virsh net-list                                  # rede default: ativa
sudo nft list ruleset | grep -i -c libvirt           # regras do libvirt: existem
```
O aviso `table ip filter is managed by iptables-nft` levou à causa: o **Docker no host** muda a política da chain FORWARD para **DROP** e bloqueia o tráfego das VMs.

**Correção**
```bash
sudo iptables -I DOCKER-USER -i virbr0 -j ACCEPT
sudo iptables -I DOCKER-USER -o virbr0 -m conntrack --ctstate RELATED,ESTABLISHED -j ACCEPT
ssh marcos@w1 "ping -c 2 8.8.8.8 | grep loss"        # 0% packet loss
```

**Correção permanente (serviço systemd)**
```bash
sudo tee /etc/systemd/system/libvirt-docker-fix.service > /dev/null <<'EOF'
[Unit]
Description=Libera o trafego das VMs libvirt na chain DOCKER-USER
After=docker.service
PartOf=docker.service

[Service]
Type=oneshot
RemainAfterExit=yes
ExecStartPre=-/usr/sbin/iptables -D DOCKER-USER -i virbr0 -j ACCEPT
ExecStartPre=-/usr/sbin/iptables -D DOCKER-USER -o virbr0 -m conntrack --ctstate RELATED,ESTABLISHED -j ACCEPT
ExecStart=/usr/sbin/iptables -I DOCKER-USER -i virbr0 -j ACCEPT
ExecStart=/usr/sbin/iptables -I DOCKER-USER -o virbr0 -m conntrack --ctstate RELATED,ESTABLISHED -j ACCEPT

[Install]
WantedBy=docker.service
EOF

sudo systemctl daemon-reload
sudo systemctl enable --now libvirt-docker-fix.service
```
- `PartOf` + `WantedBy=docker.service`: roda junto com o Docker, inclusive quando ele reinicia.
- `ExecStartPre` com `-D`: remove antes de inserir, para não duplicar (o `-` ignora erro se a regra não existir).

**Outras lições**
- A chave SSH está no PC: `ssh marcos@w1` a partir do cp1 dá `Permission denied`.
- Rodar `logs`/`exec` logo após o `apply` falha com `ContainerCreating`: usar `kubectl wait`.

### Próxima: Aula 05
- **Python:** listas e dicionários a fundo.
- **Kubernetes:** Namespaces e Resources (requests e limits de CPU e memória).