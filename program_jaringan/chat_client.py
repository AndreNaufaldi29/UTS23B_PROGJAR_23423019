# chat_client.py
import socket
import threading
import sys

HOST = '127.0.0.1'  # ganti sesuai IP server
PORT = 5051

def recv_loop(sock):
    try:
        while True:
            data = sock.recv(1024)
            if not data:
                print("[*] Terputus dari server.")
                break
            print(data.decode('utf-8').rstrip())
    except Exception as e:
        print("[!] Error recv:", e)

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        print(f"Terhubung ke chat server {HOST}:{PORT}. Ketik pesan, Enter untuk kirim.")
        t = threading.Thread(target=recv_loop, args=(s,), daemon=True)
        t.start()
        try:
            while True:
                line = sys.stdin.readline()
                if not line:
                    break
                s.sendall(line.encode('utf-8'))
        except KeyboardInterrupt:
            print("\nKeluar.")
        finally:
            s.close()

if __name__ == "__main__":
    main()
