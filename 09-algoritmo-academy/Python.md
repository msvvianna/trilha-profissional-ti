# 🍕 Modelagem Computacional e Algoritmos: Python na Pizzaria

Cada aula vira uma parte da rotina de uma pizzaria. Em cada uma: **a ideia**, **a analogia** e **um exemplo curto**.

| Data | Aulas | Tema |
|---|---|---|
| 28/12/2026 | 0 a 2 | Montando a cozinha |
| 29/12/2026 | 3 a 5 | Ligando o forno e conhecendo os ingredientes |
| 30/12/2026 | 6 a 8 | Decidir, repetir e criar receitas |
| 31/12/2026 | 9 a 11 | Truques de pizzaiolo |

---

## 📅 28/12/2026: Montando a cozinha

### Aula 0 – Introdução ao curso

**A ideia:** um **algoritmo** é uma sequência finita e clara de passos para resolver um problema. **Modelagem computacional** é representar algo do mundo real com dados e regras que o computador consegue processar.

**🍕 Na pizzaria:** o algoritmo é a receita. O modelo é a pizza descrita em números: tamanho, fatias, preço.

```python
# Modelo: quantas pizzas pedir para a festa?
pessoas = 10
fatias_por_pessoa = 3
fatias_por_pizza = 8

total_fatias = pessoas * fatias_por_pessoa
pizzas = -(-total_fatias // fatias_por_pizza)  # divisão arredondada para cima

print(pizzas)  # 4
```

### Aula 1 – Python Básico: Ambientes

**A ideia:** um **ambiente virtual** isola as bibliotecas de cada projeto, para que a versão usada em um não quebre o outro.

**🍕 Na pizzaria:** cada cozinha tem sua própria despensa. A doceria não mexe no estoque da pizzaria.

```bash
python3 -m venv .venv            # constrói a cozinha
source .venv/bin/activate        # entra nela (Linux/macOS)
pip install notebook             # abastece a despensa
pip freeze > requirements.txt    # anota o que há no estoque
deactivate                       # sai da cozinha
```

> No Windows, ative com `.venv\Scripts\activate`.

### Aula 2 – Python Básico: Jupyter Notebook

**A ideia:** o Jupyter mistura **código, texto e resultados** no mesmo documento, dividido em células que rodam uma por vez.

**🍕 Na pizzaria:** é o caderno de receitas em que você anota, testa e prova na mesma página.

```bash
jupyter notebook    # abre o caderno no navegador
```

```python
# Célula 1
sabor = "Calabresa"

# Célula 2: ela lembra do que a célula 1 fez
print(f"Saindo uma {sabor}!")  # Saindo uma Calabresa!
```

| Atalho | O que faz |
|---|---|
| `Shift + Enter` | Roda a célula e vai para a próxima |
| `Ctrl + Enter` | Roda a célula e fica nela |
| `Esc`, depois `A` ou `B` | Cria célula acima ou abaixo |
| `Esc`, depois `M` ou `Y` | Muda a célula para texto ou código |

> ⚠️ Vale a **ordem de execução**, não a ordem na página. Resultado estranho? Use *Restart Kernel and Run All Cells*.

---

## 📅 29/12/2026: Ligando o forno

### Aula 3 – Python Básico: Rodando o código

**A ideia:** o interpretador lê o código **de cima para baixo**. Há três jeitos comuns de rodar: terminal interativo, arquivo `.py` ou notebook.

**🍕 Na pizzaria:** no terminal você prova o molho na colher, no notebook testa a receita, e no arquivo `.py` faz a pizza completa.

```python
# Salve como pizza.py
print("Forno ligado!")
print("Pizza pronta!")
```

```bash
python3 pizza.py    # roda o arquivo
python3             # abre o modo interativo (saia com exit())
```

### Aula 4 – Python Básico: Tipos básicos de Python

**A ideia:** todo valor tem um **tipo**, e o tipo define o que dá para fazer com ele.

**🍕 Na pizzaria:** são os ingredientes. Farinha não se fatia e queijo não se peneira.

| Tipo | O que guarda | Exemplo |
|---|---|---|
| `int` | Número inteiro | `8` |
| `float` | Número decimal | `49.9` |
| `str` | Texto | `"Marguerita"` |
| `bool` | Verdadeiro ou falso | `True` |
| `NoneType` | Ausência de valor | `None` |

```python
fatias = 8
preco = 49.9
sabor = "Marguerita"
tem_borda = True
cupom = None

print(type(preco))              # <class 'float'>
print(f"{sabor}: R$ {preco:.2f}")  # Marguerita: R$ 49.90

# Convertendo tipos
print("8" + "2")                # 82 (junta textos)
print(int("8") + int("2"))      # 10 (soma números)
```

### Aula 5 – Python Básico: Lists, Tuples, Dicts, Sets

**A ideia:** são as **coleções**, que guardam vários valores juntos. A escolha depende de como você vai usá-los.

| Coleção | 🍕 Na pizzaria | Mutável? | Característica |
|---|---|---|---|
| `list` `[]` | Fila de pedidos | Sim | Mantém a ordem e aceita repetidos |
| `tuple` `()` | Endereço da loja | Não | Mantém a ordem e não muda |
| `dict` `{chave: valor}` | Cardápio | Sim | Busca pelo nome (chave única) |
| `set` `{}` | Sabores diferentes do dia | Sim | Sem repetidos e sem posição |

```python
pedidos = ["Calabresa", "Atum", "Calabresa"]
pedidos.append("Portuguesa")
print(pedidos[0])           # Calabresa (a contagem começa no zero)

localizacao = (-23.66, -46.53)
print(localizacao[1])       # -46.53

cardapio = {"Calabresa": 45, "Atum": 52}
cardapio["Portuguesa"] = 50
print(cardapio["Atum"])     # 52

sabores = set(pedidos)
print(len(sabores))         # 3 (a Calabresa repetida sumiu)
```

> ⚠️ `{}` cria um **dict** vazio. Para um set vazio, use `set()`.

---

## 📅 30/12/2026: Decidir, repetir e criar receitas

### Aula 6 – Uso de `if`, `elif` e `else`

**A ideia:** o programa escolhe um caminho conforme a condição. Ele testa de cima para baixo e executa **só o primeiro** bloco verdadeiro.

**🍕 Na pizzaria:** o pizzaiolo olha o termômetro e decide o que fazer.

```python
temperatura = 280

if temperatura < 250:
    print("Forno frio, espere mais um pouco")
elif temperatura <= 320:
    print("Ponto certo, pode assar!")
else:
    print("Quente demais, vai queimar!")

# Ponto certo, pode assar!
```

> A **indentação** (4 espaços) diz o que está dentro de cada bloco.

### Aula 7 – Uso de `for` e `while`

**A ideia:** use `for` para percorrer uma sequência de itens. Use `while` para repetir **enquanto** uma condição for verdadeira.

**🍕 Na pizzaria:** `for` é entregar cada pedido da lista. `while` é servir enquanto houver fatia.

```python
for numero, sabor in enumerate(["Atum", "Calabresa"], start=1):
    print(f"Pedido {numero}: {sabor}")
# Pedido 1: Atum
# Pedido 2: Calabresa

fatias = 3
while fatias > 0:
    print(f"Restam {fatias} fatias")
    fatias -= 1          # sem esta linha, o laço nunca termina!
print("Acabou!")
# Restam 3 fatias
# Restam 2 fatias
# Restam 1 fatias
# Acabou!
```

> `break` sai do laço. `continue` pula para a próxima volta.

### Aula 8 – Uso de funções

**A ideia:** uma função é um bloco de código com nome, que recebe **parâmetros** e devolve um resultado com `return`. Escreva uma vez, use quantas quiser.

**🍕 Na pizzaria:** é a receita com nome. Basta pedir "faz uma grande", sem explicar tudo de novo.

```python
def calcular_preco(base, tamanho="média"):
    """Devolve o preço da pizza conforme o tamanho."""
    if tamanho == "grande":
        return base + 15
    return base

print(calcular_preco(40))                    # 40 (usa o tamanho padrão)
print(calcular_preco(40, tamanho="grande"))  # 55
```

> `print` só **mostra** o valor na tela. `return` **entrega** o valor para o resto do programa usar.

---

## 📅 31/12/2026: Truques de pizzaiolo

### Aula 9 – Args e kwargs

**A ideia:** permitem que a função receba uma quantidade **variável** de argumentos.

- `*args` junta os argumentos posicionais em uma **tupla**.
- `**kwargs` junta os argumentos nomeados em um **dicionário**.

**🍕 Na pizzaria:** `*args` são os ingredientes extras, quantos o cliente quiser. `**kwargs` são as observações com etiqueta: "borda: catupiry".

```python
def montar_pizza(sabor, *args, **kwargs):
    print("Sabor:", sabor)
    print("Extras:", args)
    print("Observações:", kwargs)

montar_pizza("Calabresa", "cebola", "azeitona", borda="catupiry", fatias=8)
# Sabor: Calabresa
# Extras: ('cebola', 'azeitona')
# Observações: {'borda': 'catupiry', 'fatias': 8}
```

O caminho inverso também existe: os asteriscos **desempacotam** na chamada.

```python
extras = ["milho", "bacon"]
opcoes = {"borda": "cheddar"}
montar_pizza("Frango", *extras, **opcoes)
# Sabor: Frango
# Extras: ('milho', 'bacon')
# Observações: {'borda': 'cheddar'}
```

> Os nomes `args` e `kwargs` são só convenção. Quem faz o trabalho são `*` e `**`.

### Aula 10 – List comprehension

**A ideia:** cria uma lista em uma única linha, transformando e filtrando itens.

```text
[ o_que_quero   for item in coleção   if condição ]
```

**🍕 Na pizzaria:** uma esteira. As pizzas entram, só algumas passam pelo filtro e saem com a etiqueta nova.

```python
precos = [40, 55, 62, 38]

# Jeito tradicional
promocao = []
for p in precos:
    if p > 50:
        promocao.append(p - 10)

# Com list comprehension
promocao = [p - 10 for p in precos if p > 50]
print(promocao)  # [45, 52]
```
```python

nome = ["Giselle", "Marcos", "Joao", "Beatriz"]
idade = [49, 49, 21, 20]
dicionario = {k:v for k,v in zip(nome,idade)}
dicionario


```


> Se a linha ficou difícil de ler, volte para o `for` tradicional.

### Aula 11 – Generator

**A ideia:** um generator produz os valores **um por vez, sob demanda**, em vez de guardar todos na memória. Na função, o `yield` entrega um valor e **pausa** até o próximo pedido.

**🍕 Na pizzaria:** a lista é assar 1.000 pizzas e empilhar tudo no balcão. O generator é assar cada uma quando o cliente pede.

```python
def forno(quantidade):
    for n in range(1, quantidade + 1):
        yield f"Pizza {n}"

pedido = forno(3)
print(next(pedido))   # Pizza 1
print(next(pedido))   # Pizza 2

for pizza in pedido:  # continua de onde parou
    print(pizza)      # Pizza 3
```

Trocar os colchetes por parênteses cria uma **generator expression**:

```python
import sys

lista = [n * 2 for n in range(1_000_000)]
gerador = (n * 2 for n in range(1_000_000))

print(sys.getsizeof(lista) > 1_000_000)  # True (a lista passa de 1 MB)
print(sys.getsizeof(gerador) < 1_000)    # True (o gerador ocupa poucos bytes)
```

> ⚠️ Um generator só pode ser percorrido **uma vez**. Para repetir, crie outro.

---

## 🧾 Resumo

| Conceito | Lembre assim |
|---|---|
| Algoritmo | A receita |
| Ambiente virtual | Uma despensa por projeto |
| Jupyter | Caderno de receitas que executa |
| Tipos | Os ingredientes |
| `list` / `tuple` / `dict` / `set` | Fila / endereço / cardápio / sabores únicos |
| `if` / `elif` / `else` | Olhar o termômetro e decidir |
| `for` / `while` | Para cada pedido / enquanto houver fatia |
| Função | Receita com nome |
| `*args` / `**kwargs` | Extras à vontade / observações etiquetadas |
| List comprehension | Esteira com filtro |
| Generator | Pizza feita na hora |

## 🏆 Desafio final

Este exemplo junta quase tudo. Tente prever a saída antes de rodar:

```python
cardapio = {"Calabresa": 45, "Atum": 52, "Portuguesa": 50}

def fechar_conta(*sabores, **opcoes):
    total = sum([cardapio[s] for s in sabores if s in cardapio])
    if opcoes.get("entrega"):
        total += 8
    return total

print(fechar_conta("Atum", "Calabresa", "Sushi", entrega=True))
```

<details>
<summary>Ver resposta</summary>

`105`: 52 + 45 = 97, o "Sushi" é ignorado porque não está no cardápio, e a entrega soma 8.

</details>