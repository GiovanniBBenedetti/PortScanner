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
    
    

# Testando
host = "172.16.33.41"
port = 22
if check_port(host, port):
    print(f"Porta {port} ABERTA em {host}")
else:
    print(f"Porta {port} fechada em {host}")    