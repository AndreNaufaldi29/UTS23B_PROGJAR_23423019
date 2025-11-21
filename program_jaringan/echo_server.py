# echo_server.py
import socket

HOST = '0.0.0.0'
PORT = 5050

def run_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"Echo server berjalan di {HOST}:{PORT}")
        while True:
            conn, addr = s.accept()
            with conn:
                print("Terhubung oleh:", addr)
                while True:
                    data = conn.recv(1024)
                    if not data:
                        break
                    text = data.decode('utf-8', errors='replace')
                    print(f"Pesan dari {addr}: {text}")
                    conn.sendall(data)  # echo balik

if __name__ == "__main__":
    try:
        run_server()
    except KeyboardInterrupt:
        print("\nServer dihentikan.")
