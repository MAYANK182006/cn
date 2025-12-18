import socket
from datetime import datetime
HOST = "127.0.0.1"
PORT = 5555
def run_client() -> None:
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((HOST, PORT))

    print(f"CLIENT - Connected to Server {HOST}:{PORT}\n")
    try:
        while True:
            message = input("Client: ")
            client_socket.send(message.encode())

            if message.lower() == "quit":
                print("Connection closed by Client")
                break

            reply = client_socket.recv(1024).decode()

            if not reply:
                print("Server disconnected.")
                break

            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"[{timestamp}] Server: {reply}")

            if reply.lower() == "quit":
                print("Connection closed by Server")
                break
    finally:
        client_socket.close()
        print("Client closed.")


if __name__ == "__main__":
    run_client()
