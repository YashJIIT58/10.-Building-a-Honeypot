import socket
from datetime import datetime

HOST="0.0.0.0"
PORT=8080
LOG_FILE="logs/connections.log"

server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
server.bind((HOST,PORT))
server.listen(5)

print(f"[*] Honeypot listening on {HOST}:{PORT}")

while True:
    client,addr=server.accept()
    ts=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line=f"{ts} | {addr[0]}:{addr[1]} connected\n"
    print(line.strip())
    with open(LOG_FILE,"a",encoding="utf-8") as f:
        f.write(line)
    try:
        client.sendall(b"Service temporarily unavailable\r\n")
    except OSError:
        pass
    client.close()
