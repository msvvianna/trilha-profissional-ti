uso_disco = int(input("Digite o uso de disco em %: "))
uso_cpu = int(input("Digite o uso de cpu em %: "))
status_pod = input("Digite o status do pod (ex: Running, Pending, CrashLoopBackOff): ").strip()
cpu = float(input("Digite o uso de CPU em %: "))
memoria = float(input("Digite o uso de memória em %: "))

if uso_disco > 80:
    print("Disco quase cheio.")
else:
    print("Disco OK.")
    
if uso_cpu >= 90:
    print("CRITICO")
elif uso_cpu >= 70:
    print("ATENÇÃO")
else:
    print("OK")
  
if status_pod.lower() == "running":
    print("Pod saudável")
else:
    print(f"Investigar o pod: {status_pod}")    

if cpu > 80 and memoria > 80:
    print("Escalar o deployment")
elif cpu > 80 or memoria > 80:
    print("Monitorar")
else:
    print("Tudo normal")
    