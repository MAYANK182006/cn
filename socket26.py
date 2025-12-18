import socket
from datetime import datetime

HOST = "127.0.0.1"  # loopback ensures both scripts talk on same machine
PORT = 5555
def run_server() -> None:
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # allows quick restart without "address already in use" errors
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen(1)
    print(f"SERVER - Waiting for Client on {HOST}:{PORT} ...")
    client_socket, address = server_socket.accept()
    print(f"Client connected from {address}\n")
    try:
        while True:
            message = client_socket.recv(1024).decode()
            if not message:
                print("Client disconnected.")
                break
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"[{timestamp}] Client: {message}")
            if message.lower() == "quit":
                print("Connection closed by Client")
                break
            reply = input("Server: ")
            client_socket.send(reply.encode())
            if reply.lower() == "quit":
                print("Connection closed by Server")
                break
    finally:
        client_socket.close()
        server_socket.close()
        print("Server closed.")


if __name__ == "__main__":
    run_server()

