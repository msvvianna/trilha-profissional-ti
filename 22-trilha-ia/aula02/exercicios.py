nome_servidor = input("Digite o nome do servidor: ")
qtd_cpus = int(input("Digite a quantidade de CPUs: "))

print(f"O servidor {nome_servidor} tem {qtd_cpus} CPUs.")

total_ram = float(input("Digite a quantidade de RAM (em GB): "))
total_ram_usada = float(input("Digite a quantidade de RAM usada (em GB): "))
ram_livre = total_ram - total_ram_usada
print(f"RAM livre: {ram_livre:.1f} GB")
porcentagem_ram_usada = (total_ram_usada / total_ram) * 100
print(f"Porcentagem de RAM usada: {porcentagem_ram_usada:.1f}%")