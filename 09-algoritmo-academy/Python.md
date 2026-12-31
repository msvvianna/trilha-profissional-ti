# Modelagem Computacional e algoritmos

## 📅 28/12/2026

### Aula 0 – Introdução ao curso

### Aula 1 – Python Básico: Ambientes

- install vscode
- install pyenv

```bash
pyenv install 3.10.10
pyenv shell 3.10.10
```
Exemplo:

```bash
mkdir curso-python; cd curso-python; code .
python -m venv venv
source venv/bin/activate
pip install pandas
```

```console
~/trilha-profissional-ti-2026/09-algoritmo-academy/curso-python main* > echo "print('Hello World!')" > teste.py
~/trilha-profissional-ti-2026/09-algoritmo-academy/curso-python main* > python3 teste.py
Hello World!
```

### Aula 2 – Python Básico: Jupyter Notebook

**Instalação: **

```bash
pip install notebook ipykernel scikit-learn pandas numpy matplotlib # Instalar libs
jupyter notebook # Para abrir no browser

```
**Basico:**
- Web ou Local
- Celulas
- Markdown
- code

## 📅 29/12/2026

### Aula 3 – Python Básico: Rodando o codigo

```bash
source venv/bin/activate
echo 'print("Hello World!!!")' > main.py
python main.py
```

### Aula 4 – Python Básico: Tipos basicos de Python

**Tipos escalares e primitivos:**

**• int:** números inteiros sem casas decimais e de precisão arbitrária (ex.: 42, -10). A divisão / sempre retorna float, enquanto // faz divisão inteira.
**• float:** números de ponto flutuante/decimais (ex.: 3.14, -0.5). Atenção a arredondamentos binários clássicos (0.1 + 0.2 não é exatamente 0.3).
**• complex:** números complexos com parte real e imaginária usando j (ex.: 2 + 3j).
**• str:** textos (cadeias de caracteres) entre aspas simples ou duplas (ex.: "olá", 'linux'). É imutável e input() sempre retorna str.
**• bool:** valores lógicos True e False. Na prática, é subclasse de int (True == 1, False == 0).
**• NoneType:** representa ausência de valor (None); costuma ser verificado com is / is not.
**• bytes e bytearray:** sequências de bytes para dados binários (bytes é imutável; bytearray é mutável).

### Aula 5 – Python Básico: Lists, Tuples, dicts, sets ....

**Coleções básicas (muito usadas junto aos tipos primitivos)**

**• list:** ordenada e mutável (ex.: [1, 2, 3]).
**• tuple:** ordenada e imutável (ex.: (1, "a")).
**• dict:** pares chave: valor (ex.: {"host": "srv01", "porta": 22}).
**• set / frozenset:** conjuntos de itens únicos (sem duplicatas); set é mutável e frozenset é imutável. Para conjunto vazio, use set(), já que {} cria um dict.

```python
lista [1,2,3,4,5,6, True, "Rapha", (3j+3j)]
lista
[1, 2, 3, 4, 5, 6, True, 'Rapha', (3+3j)]

lista.append("string")
lista
[1, 2, 3, 4, 5, 6, True, 'Rapha', (3+3j), 'string']

x = lista.pop()
x
(3+3j)

lista
[1, 2, 3, 4, 5, 6, True, 'Rapha']

lista[0]
1

lista[-1]
Rapha

lista[0:4]
[1, 2, 3, 4, 5]
``` 

```python
dicionario = {"nome":"marcos", "idade":"49"}
dicionario["cidade"] = "SP"

dicionario
{"nome":"marcos", "idade":"49", "cidade":"SP"}

dicionario["idade"]
49
``` 

## 📅 30/12/2026

# Python – Estruturas de Controle e Funções

## Aula 6 – Uso de `if`, `elif` e `else`

### 1. O que são estruturas condicionais?

Imagine que você está em uma rua e encontra um semáforo:

- Se estiver verde, você atravessa.
- Se estiver amarelo, tenha atenção.
- Se estiver vermelho, pare.

Em Python, utilizamos as estruturas condicionais para fazer o programa tomar decisões de acordo com determinadas condições.

### 2. Estrutura `if`

O `if` significa **SE**.

Ele executa um bloco de código somente quando uma condição é verdadeira (`True`).

**Exemplo:**

```python
idade = 20

if idade >= 18:
    print("Você é maior de idade!")
```

**Explicação:**
- O programa verifica se a idade é maior ou igual a 18.
- Como a condição é verdadeira, ele executa o `print()`.

### 3. Estrutura `else`

O `else` significa **SENÃO**.

Ele é executado quando a condição do `if` é falsa.

**Exemplo:**

```python
idade = 16

if idade >= 18:
    print("Você é maior de idade!")
else:
    print("Você é menor de idade!")
```

**Resultado:**

```text
Você é menor de idade!
```

### 4. Estrutura `elif`

O `elif` significa **SENÃO SE**.

É utilizado quando precisamos verificar várias condições diferentes.

Imagine uma escola que classifica as notas dos alunos:

```python
nota = 7

if nota >= 9:
    print("Excelente!")
elif nota >= 7:
    print("Aprovado!")
elif nota >= 5:
    print("Recuperação!")
else:
    print("Reprovado!")
```

**Resultado:**

```text
Aprovado!
```

O Python verifica as condições de cima para baixo e executa somente o primeiro bloco verdadeiro.

### 5. Resumo das estruturas

| Estrutura | Significado | Função |
|---|---|---|
| `if` | Se | Verifica uma condição |
| `elif` | Senão se | Verifica outra condição |
| `else` | Senão | Executa quando nenhuma condição anterior é verdadeira |

### 6. Exemplo prático – Controle de acesso

```python
usuario = "admin"
senha = "1234"

if usuario == "admin" and senha == "1234":
    print("Acesso permitido!")
else:
    print("Usuário ou senha incorretos!")
```

### 7. Exercício para praticar

Crie um programa que receba a idade de uma pessoa e informe:

- Menor de 12 anos: Criança.
- De 12 até 17 anos: Adolescente.
- De 18 até 59 anos: Adulto.
- 60 anos ou mais: Idoso.

---

## Aula 7 – Uso de `for` e `while`

### 1. O que são estruturas de repetição?

Imagine que você precisa lavar 10 pratos.

Você poderia escrever o mesmo comando 10 vezes, mas seria trabalhoso.

Em programação, utilizamos estruturas de repetição para executar uma tarefa várias vezes automaticamente.

Existem duas estruturas principais:

- `for`: quando sabemos quantas vezes queremos repetir.
- `while`: quando queremos repetir enquanto uma condição for verdadeira.

### 2. Estrutura `for`

O `for` é utilizado para percorrer uma sequência de elementos ou repetir uma tarefa determinada quantidade de vezes.

**Exemplo:**

```python
for numero in range(5):
    print("Olá, Python!")
```

**Resultado:**

```text
Olá, Python!
Olá, Python!
Olá, Python!
Olá, Python!
Olá, Python!
```

O comando `range(5)` gera cinco valores: 0, 1, 2, 3 e 4.

### 3. Utilizando `for` com números

```python
for numero in range(1, 6):
    print(numero)
```

**Resultado:**

```text
1
2
3
4
5
```

Observe que o número final do `range()` não é incluído.

### 4. Utilizando `for` com listas

Imagine uma lista de servidores que precisam ser verificados.

```python
servidores = ["server01", "server02", "server03"]

for servidor in servidores:
    print("Verificando:", servidor)
```

**Resultado:**

```text
Verificando: server01
Verificando: server02
Verificando: server03
```

O `for` percorre cada elemento da lista automaticamente.

### 5. Estrutura `while`

O `while` significa **ENQUANTO**.

Ele repete um bloco de código enquanto determinada condição for verdadeira.

Imagine um elevador que precisa subir até o quinto andar.

```python
andar = 1

while andar <= 5:
    print("Andar:", andar)
    andar += 1
```

**Resultado:**

```text
Andar: 1
Andar: 2
Andar: 3
Andar: 4
Andar: 5
```

**Entendendo o código:**

- `andar = 1`: começa no primeiro andar.
- `while andar <= 5`: repete enquanto o andar for menor ou igual a 5.
- `andar += 1`: aumenta o andar em uma unidade a cada repetição.

### 6. Cuidado com o loop infinito!

Imagine um elevador que nunca para de subir!

Isso acontece quando a condição do `while` nunca se torna falsa.

**Exemplo incorreto:**

```python
contador = 1

while contador <= 5:
    print(contador)
```

Nesse caso, o contador nunca aumenta e o programa fica repetindo infinitamente.

**Exemplo correto:**

```python
contador = 1

while contador <= 5:
    print(contador)
    contador += 1
```

### 7. Diferença entre `for` e `while`

| Estrutura | Quando utilizar? | Exemplo |
|---|---|---|
| `for` | Quando sabemos a quantidade de repetições ou temos uma sequência | Percorrer uma lista de servidores |
| `while` | Quando dependemos de uma condição | Repetir até uma senha estar correta |

### 8. Comandos adicionais

**`break` – Interrompe o loop**

```python
for numero in range(1, 10):
    if numero == 5:
        break

    print(numero)
```

O loop termina quando chega ao número 5.

**`continue` – Pula uma repetição**

```python
for numero in range(1, 6):
    if numero == 3:
        continue

    print(numero)
```

**Resultado:**

```text
1
2
4
5
```

O número 3 foi ignorado.

### 9. Exemplo prático – Monitoramento de servidores

```python
servidores = ["web01", "web02", "db01"]

for servidor in servidores:
    print(f"Verificando disponibilidade do {servidor}...")
    print("Servidor verificado!")
```

### 10. Exercícios para praticar

1. Crie um programa que imprima os números de 1 até 10 utilizando `for`.
2. Crie um programa que imprima os números pares de 1 até 20.
3. Utilize `while` para contar de 10 até 1.
4. Crie um programa que solicite uma senha até que o usuário digite a senha correta.

---

## Aula 8 – Uso de funções

### 1. O que são funções?

Imagine uma máquina de café:

1. Você coloca água e café.
2. Aperta um botão.
3. A máquina prepara o café.
4. Você recebe o resultado.

Em Python, uma função funciona de maneira semelhante: você cria um bloco de código que executa uma tarefa específica e pode reutilizá-lo sempre que precisar.

Isso evita repetir código e facilita a organização dos programas.

### 2. Criando uma função com `def`

Em Python, utilizamos a palavra `def` para criar uma função.

**Exemplo:**

```python
def saudacao():
    print("Olá! Bem-vindo ao Python!")
```

Observe que, até aqui, apenas criamos a função.

Para executá-la, precisamos chamá-la:

```python
saudacao()
```

**Resultado:**

```text
Olá! Bem-vindo ao Python!
```

### 3. Funções com parâmetros

Imagine uma máquina que prepara café com açúcar ou sem açúcar.

Podemos passar informações para uma função utilizando parâmetros.

**Exemplo:**

```python
def saudacao(nome):
    print(f"Olá, {nome}!")

saudacao("Marcos")
saudacao("João")
saudacao("Maria")
```

**Resultado:**

```text
Olá, Marcos!
Olá, João!
Olá, Maria!
```

O parâmetro `nome` recebe um valor diferente a cada chamada.

### 4. Funções com mais de um parâmetro

Podemos receber várias informações dentro de uma função.

**Exemplo:**

```python
def somar(numero1, numero2):
    resultado = numero1 + numero2
    print(resultado)

somar(10, 20)
somar(5, 15)
```

**Resultado:**

```text
30
20
```

### 5. Utilizando `return`

O `return` permite que uma função devolva um resultado para quem a chamou.

Imagine uma calculadora: você informa dois números e recebe o resultado para utilizar em outra parte do programa.

**Exemplo:**

```python
def somar(numero1, numero2):
    resultado = numero1 + numero2
    return resultado

total = somar(10, 20)

print("Resultado:", total)
```

**Resultado:**

```text
Resultado: 30
```

**Qual a diferença entre `print()` e `return`?**

- `print()`: mostra uma informação na tela.
- `return`: devolve um valor para ser utilizado em outras partes do programa.

### 6. Funções com valores padrão

Podemos definir um valor padrão para um parâmetro.

**Exemplo:**

```python
def saudacao(nome="Visitante"):
    print(f"Olá, {nome}!")

saudacao()
saudacao("Marcos")
```

**Resultado:**

```text
Olá, Visitante!
Olá, Marcos!
```

Se nenhum nome for informado, a função utiliza `Visitante`.

### 7. Exemplo prático – Calculadora

Vamos criar uma calculadora simples utilizando funções.

```python
def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Não é possível dividir por zero!"

    return a / b


print("Soma:", somar(10, 5))
print("Subtração:", subtrair(10, 5))
print("Multiplicação:", multiplicar(10, 5))
print("Divisão:", dividir(10, 5))
```

**Resultado:**

```text
Soma: 15
Subtração: 5
Multiplicação: 50
Divisão: 2.0
```

Observe como cada função possui uma responsabilidade específica.

### 8. Exemplo prático – Monitoramento de infraestrutura

Como exemplo de automação, podemos criar uma função que verifica o status de um servidor.

```python
def verificar_servidor(nome, status):

    if status == "online":
        print(f"{nome}: Servidor funcionando!")

    else:
        print(f"{nome}: ATENÇÃO! Servidor indisponível!")


verificar_servidor("WEB01", "online")
verificar_servidor("DB01", "offline")
```

**Resultado:**

```text
WEB01: Servidor funcionando!
DB01: ATENÇÃO! Servidor indisponível!
```

### 9. Resumo dos principais conceitos

| Comando | Função |
|---|---|
| `def` | Cria uma função |
| Parâmetro | Recebe informações |
| Argumento | Valor enviado para a função |
| `return` | Devolve um resultado |
| `print()` | Exibe informações na tela |

### 10. Exercícios para praticar

1. Crie uma função chamada `dobro()` que receba um número e retorne o dobro dele.
2. Crie uma função chamada `media()` que receba três notas e retorne a média.
3. Crie uma função chamada `verificar_idade()` que informe se uma pessoa é maior ou menor de idade.
4. Crie uma função chamada `verificar_servidor()` que receba o nome e o status de um servidor e informe se ele está online ou offline.

---

## Revisão geral das três aulas

| Conceito | Analogia | Aplicação |
|---|---|---|
| `if / elif / else` | Tomar uma decisão | Verificar se um servidor está online |
| `for` | Repetir uma tarefa determinada quantidade de vezes | Verificar vários servidores |
| `while` | Repetir enquanto uma condição for verdadeira | Tentar conectar até conseguir |
| `def` | Criar uma máquina que executa uma tarefa | Criar funções reutilizáveis |
| `return` | Entregar o resultado de uma máquina | Retornar o resultado de um cálculo |

**Dica final:** Aprender Python é como aprender a montar peças de LEGO. Primeiro você entende cada peça separadamente. Depois começa a combiná-las para construir programas cada vez maiores e mais inteligentes!