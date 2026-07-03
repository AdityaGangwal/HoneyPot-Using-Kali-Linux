import socket
from datetime import datetime

HOST = "0.0.0.0"
PORT = 2222

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(5)

print("[+] SSH Honeypot running...")

# Proper input handler
def receive_input(client):
    data = b""
    while not data.endswith(b""):
        chunk = client.recv(1024)
        if not chunk:
            break
        data += chunk
    # Handle binary/malformed input safely
    return data.decode(errors="ignore").strip()

while True:
    client, addr = server.accept()
    ip = addr[0]

    log_conn = f"{datetime.now()} | Connection from {ip}\n"
    print(log_conn)

    with open("logs.txt", "a") as f:
        f.write(log_conn)

    # Fake SSH banner
    client.send(b"SSH-2.0-OpenSSH_7.4\r\n")

    try:
        client.send(b"login as: ")
        username = receive_input(client)

        client.send(f"{username}@server's password: ".encode())
        password = receive_input(client)

        log = f"{datetime.now()} | IP: {ip} | USER: {username} | PASS: {password}\n"

        print("[LOG]", log)

        with open("logs.txt", "a") as f:
            f.write(log)

        # Simulate delay (real servers don’t respond instantly)
        import time
        time.sleep(2)

        client.send(b"Permission denied, please try again.\n")

    except Exception as e:
        print("[ERROR]", e)

    client.close()
