servidores = ["cp1", "w1", "w2", "db01"]
discos = [55, 83, 91, 40, 78]

for servidor in servidores:
    print(f"Servidor: {servidor}")

for i in range(5):
    print(f"Backup {i + 1} de 5")

contador = 0   
for disco in discos:
    if disco > 80:
        print("ALERTA")
        contador += 1
    else:
        print("OK")   
print(f"Total de discos com alerta: {contador}")

media = sum(discos) / len(discos)
print(f"Média de espaço em disco: {media:.1f}")

tentativas = 0
resposta = input("A Conexão esta OK? (s/n):")
while resposta.lower() == "n" and tentativas < 2:
    tentativas += 1
    resposta = input("A Conexão esta OK? (s/n):")
    
print("Conexão OK!") if resposta.lower() == "s" else print("Falhou após 3 tentativas!")