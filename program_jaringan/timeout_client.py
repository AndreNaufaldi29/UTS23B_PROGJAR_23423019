# timeout_client.py
import socket

HOST = '127.0.0.1'  # ganti IP server
PORT = 5050         # contoh: echo server di 5050

def run():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        sock.settimeout(3.0)  # timeout untuk connect = 3 detik
        sock.connect((HOST, PORT))
    except socket.timeout:
        print("Koneksi timeout!")
        sock.close()
        return
    except Exception as e:
        print("Gagal konek:", e)
        sock.close()
        return

    try:
        # setelah connect, set timeout untuk operasi baca = 2 detik
        sock.settimeout(2.0)
        pesan = "Tes Koneksi"
        sock.sendall(pesan.encode('utf-8'))
        try:
            data = sock.recv(1024)  # jika lebih dari 2 detik, socket.timeout dikibarkan
            print("Terima balikan:", data.decode('utf-8'))
        except socket.timeout:
            print("Koneksi timeout!")
    finally:
        sock.close()

if __name__ == "__main__":
    run()
