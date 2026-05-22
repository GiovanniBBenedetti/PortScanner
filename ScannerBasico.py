

import socket
def check_port(host, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(2) # timeout de 2 segundos
        result = s.connect_ex((host, port))
        s.close()
        if result == 0:
            return True # porta aberta
        else:
            return False # porta fechada
    except socket.error:
        return False # erro de conexao
    
    
ip = input("Digite o número de IP: ") 
port = int(input("Digite a porta que deseja scanear: "))

if check_port(ip, port):
    print(f"\nPorta {port} ABERTA em {ip}")
else:
    print(f"\nPorta {port} fechada em {ip}")    