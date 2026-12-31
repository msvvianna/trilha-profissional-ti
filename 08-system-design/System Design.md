# 🏗️ System Designer: Aulas 1 a 4

> **Fio condutor:** projetar um sistema é como projetar um restaurante. Cozinhar bem (programar) não basta: é preciso pensar em salão, cozinha, garçons, filas e no que acontece quando o fogão quebra em pleno sábado à noite.

| Data | Aula | Ideia em uma frase |
|---|---|---|
| 28/12/2026 | 1. Introdução ao Curso | Por que aprender a projetar sistemas |
| 29/12/2026 | 2. Aula Introdutória | O que é System Design e como pensar nele |
| 30/12/2026 | 3. Introdução a Protocolos | As regras de conversa entre máquinas |
| 31/12/2026 | 4. Introdução ao Modelo OSI | As 7 camadas que organizam essa conversa |

---

## 📅 28/12/2026

### 🚀 Aula 1 – Introdução ao Curso – Call to Action

**O que é:** o convite para mudar de papel: de quem *constrói uma parte* para quem *entende e desenha o todo*.

**🍽️ Analogia:** o cozinheiro pergunta "como faço este prato?". O dono do restaurante pergunta "como sirvo 500 pratos por noite sem ninguém esperar uma hora?". System Design é a segunda pergunta.

**Pontos-chave**

- Não existe arquitetura perfeita, existem **trade-offs** (ganha-se aqui, paga-se ali).
- O "porquê" de uma decisão vale tanto quanto a ferramenta escolhida.
- Só se aprende praticando: desenhar, questionar e redesenhar.

**💡 Exemplo:** um site roda em um único servidor.

- *Visão de quem constrói:* "está funcionando".
- *Visão de System Designer:* "e se ele cair? E se o acesso crescer 10 vezes? Onde está o backup?"

**🎯 Call to action:** escolha um sistema que você usa todo dia e desenhe em 5 minutos as caixinhas que você imagina que existem por trás dele.

---

## 📅 29/12/2026

### 🧭 Aula 2 – Aula Introdutória

**O que é:** System Design é definir **componentes, responsabilidades e comunicação** de um sistema para atender a requisitos.

**🍽️ Analogia:** antes de abrir o restaurante, você decide o cardápio (o que ele faz) e a qualidade do serviço (como ele se comporta).

**Os dois tipos de requisito**

| Tipo | Pergunta | No restaurante | No sistema |
|---|---|---|---|
| **Funcional** | O que faz? | Servir pizza | Encurtar uma URL |
| **Não funcional** | Quão bem faz? | Entregar em 20 minutos | Responder em menos de 100 ms |

**Vocabulário essencial**

- **Escalabilidade:** aguentar mais clientes.
  - *Vertical:* um fogão maior (mais CPU e RAM).
  - *Horizontal:* mais fogões (mais servidores).
- **Disponibilidade:** estar aberto quando o cliente chega.
- **Latência:** tempo que um pedido leva para ser atendido.
- **Throughput:** quantos pedidos são atendidos por minuto.

**💡 Exemplo:** desenho básico de um encurtador de URL.

```text
Usuário → Load Balancer → Servidores da aplicação → Cache → Banco de dados
          (recepcionista)  (cozinheiros)            (balcão) (despensa)
```

O **cache** é o balcão com os pratos mais pedidos já à mão. Se o link não estiver nele, a aplicação busca no banco, a despensa.

---

## 📅 30/12/2026

### 🤝 Aula 3 – Protocolos de Redes – Introdução a Protocolos

**O que é:** protocolo é um **conjunto de regras** que define como duas máquinas conversam: formato, ordem das mensagens e o que fazer quando algo dá errado.

**🍽️ Analogia:** há um ritual entre cliente e garçom: chamar, pedir, confirmar, receber. Se o cliente fala japonês e o garçom só entende português, a comida não chega, mesmo com a cozinha perfeita.

**Protocolos que você encontra todo dia**

| Protocolo | Para que serve | Em linguagem de gente |
|---|---|---|
| **IP** | Endereçar e encaminhar pacotes | O endereço no envelope |
| **TCP** | Entregar com confirmação e em ordem | Carta registrada |
| **UDP** | Enviar rápido, sem garantia de entrega | Gritar o recado pela janela |
| **DNS** | Traduzir nome em IP | A agenda de contatos |
| **HTTP/HTTPS** | Trocar conteúdo na web | O pedido ao garçom (no HTTPS, em envelope lacrado) |

**💡 Exemplo:** o TCP se apresenta antes de conversar (*three-way handshake*).

```text
Cliente  → SYN      "Oi, podemos conversar?"
Servidor → SYN-ACK  "Podemos! Você me ouve?"
Cliente  → ACK      "Ouço. Vamos lá!"
```

**⚖️ Trade-off:**

- **TCP** para o que não pode faltar nem um pedaço: transferência de arquivos, acesso a banco de dados.
- **UDP** quando chegar rápido importa mais que chegar completo: chamada de voz, jogo online.

---

## 📅 31/12/2026

### 🎂 Aula 4 – Protocolos de Rede – Introdução ao Modelo OSI

**O que é:** o *Open Systems Interconnection* é um **modelo de referência** que divide a comunicação em rede em **7 camadas**, cada uma com uma responsabilidade. Na prática, a internet usa a pilha TCP/IP, mas o OSI continua sendo o mapa comum para estudar e diagnosticar redes.

**🍽️ Analogia:** um pedido de delivery. Cada pessoa cuida da sua etapa e não precisa saber fazer o trabalho das outras.

| # | Camada | O que faz | No delivery | Exemplos |
|---|---|---|---|---|
| 7 | **Aplicação** | Serviços de rede para os programas | O cliente faz o pedido | HTTP, DNS, SSH |
| 6 | **Apresentação** | Formato, criptografia, compressão | Traduzir e lacrar o pedido | TLS*, JPEG, UTF-8 |
| 5 | **Sessão** | Abrir, manter e encerrar o diálogo | Manter a ligação ativa | NetBIOS, RPC |
| 4 | **Transporte** | Entrega entre processos, por portas | Conferir se todos os itens chegaram | TCP, UDP |
| 3 | **Rede** | Endereço lógico e rota | Escolher o caminho até a casa | IP, ICMP, roteador |
| 2 | **Enlace** | Entrega dentro da rede local | O trecho de uma esquina à outra | Ethernet, MAC, switch |
| 1 | **Física** | Transmitir os bits | A rua e a moto | Cabo, fibra, rádio |

\* *O TLS não se encaixa perfeitamente em uma única camada. A 6 é a associação didática mais comum.*

**🧠 Para decorar (da 7 à 1):** **A**na **P**reparou **S**eis **T**ortas **R**echeadas **E** **F**ritas.

**📦 Encapsulamento:** ao descer as camadas, a mensagem ganha embalagens, como uma boneca russa. No destino, elas são abertas na ordem inversa.

```text
Dados → Segmento (4) → Pacote (3) → Quadro (2) → Bits (1)
```

**💡 Exemplo:** "o site não abre!" Investigando de baixo para cima:

| Camada | Pergunta | Teste no Linux |
|---|---|---|
| 1 e 2 | O link está ativo? | `ip link` |
| 3 | Chego ao IP do destino? | `ping 192.0.2.10` |
| 4 | A porta está aberta? | `nc -zv 192.0.2.10 443` |
| 7 | O nome resolve? | `dig exemplo.com` |
| 7 | A aplicação responde? | `curl -I https://exemplo.com` |

> ⚠️ Ping sem resposta nem sempre é defeito: muitos firewalls bloqueiam ICMP. Confirme testando a porta.

---

## 🧩 Como tudo se conecta

1. **Aula 1:** passe a olhar para o todo.
2. **Aula 2:** o todo é feito de componentes, guiados por requisitos.
3. **Aula 3:** os componentes conversam por protocolos.
4. **Aula 4:** o OSI mostra em qual camada cada parte da conversa acontece.

## ✅ Teste rápido

1. "O sistema deve responder em até 200 ms" é requisito funcional ou não funcional?
2. TCP ou UDP para uma chamada de voz ao vivo? Por quê?
3. O ping funciona, mas a porta 443 recusa a conexão. Por qual camada você começa a investigar?

<details>
<summary>Ver respostas</summary>

1. Não funcional: descreve *quão bem* o sistema faz algo.
2. Em geral, UDP: um pacote atrasado já não serve, então é melhor seguir em frente do que esperar o reenvio.
3. Pela camada 4: a 3 já respondeu. Verifique se o serviço está escutando na porta e se o firewall a libera.

</details>