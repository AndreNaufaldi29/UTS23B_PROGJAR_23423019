# echo_client.py
import socket

HOST = '127.0.0.1'  # ganti ke IP server kalau beda mesin
PORT = 5050

def run_client():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        pesan = "Tes Koneksi"
        print("Mengirim:", pesan)
        s.sendall(pesan.encode('utf-8'))
        data = s.recv(1024)
        print("Terima balikan:", data.decode('utf-8'))

if __name__ == "__main__":
    run_client()
