# chat_server.py
import socket
import threading

HOST = '0.0.0.0'
PORT = 5051

clients = []
clients_lock = threading.Lock()

def broadcast(message: bytes, sender_sock):
    with clients_lock:
        for c in clients:
            if c is not sender_sock:
                try:
                    c.sendall(message)
                except Exception:
                    # ignore gagal kirim, nanti cleanup
                    pass

def handle_client(conn, addr):
    print(f"[+] Client terhubung: {addr}")
    with conn:
        with clients_lock:
            clients.append(conn)
        try:
            while True:
                data = conn.recv(1024)
                if not data:
                    break
                text = data.decode('utf-8', errors='replace').strip()
                print(f"[{addr}] {text}")
                # broadcast ke client lain (bentuk: "ip:port: pesan")
                broadcast(f"{addr[0]}:{addr[1]} > {text}\n".encode('utf-8'), conn)
        except ConnectionResetError:
            pass
        finally:
            with clients_lock:
                if conn in clients:
                    clients.remove(conn)
            print(f"[-] Client putus: {addr}")

def run_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"Chat server berjalan di {HOST}:{PORT}")
        try:
            while True:
                conn, addr = s.accept()
                t = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
                t.start()
        except KeyboardInterrupt:
            print("\nServer dihentikan.")

if __name__ == "__main__":
    run_server()
