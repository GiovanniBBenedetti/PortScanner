import socket
import time

def check_port(host, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(2)  # timeout de 2 segundo

        result = s.connect_ex((host, port))
        s.close()

        if result == 0:
            return True  # porta aberta
        else:
            return False  # porta fechada

    except socket.error:
        return False     # erro de conexao



ip = input("Digite o IP: ")
inicio = int(input("Digite a porta inicial: "))
fim = int(input("Digite a porta final: "))


abertas = 0
fechadas = 0


tempo_inicio = time.time()

print(f"\nEscaneando portas de {inicio} até {fim} no IP {ip}...\n")


for porta in range(inicio, fim + 1):

    if check_port(ip, porta):
        print(f"[ABERTA] Porta {porta}")
        abertas += 1
    else:
        fechadas += 1


tempo_fim = time.time()
tempo_total = tempo_fim - tempo_inicio


print(f"Total de portas abertas: {abertas}")
print(f"Total de portas fechadas: {fechadas}")
print(f"Tempo total da varredura: {tempo_total:.2f} segundos")