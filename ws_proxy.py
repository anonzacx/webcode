# Buat file skripnya dulu
cat > ws_proxy.py <<EOF
import socket, threading
def proxy(conn, addr):
    try:
        remote = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        remote.connect(('127.0.0.1', 22))
        while True:
            data = conn.recv(4096)
            if not data: break
            remote.sendall(data)
    except: pass
    finally: conn.close()
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(('0.0.0.0', 8880))
s.listen(100)
while True:
    conn, addr = s.accept()
    threading.Thread(target=proxy, args=(conn, addr)).start()
EOF

# Jalankan di background
screen -dmS ws_server python3 ws_proxy.py
