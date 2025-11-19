import socket
import threading
import time

clients = []
chat = []  # stores Message objects


class Message:
    def __init__(self, user, text):
        self.user = user
        self.text = text
        self.timestamp = time.time()


def clean_old_messages():
    global chat
    now = time.time()
    chat = [msg for msg in chat if now - msg.timestamp <= 60]


def broadcast(message):
    """Send message to all connected clients"""
    for client in clients:
        try:
            client.send(message.encode())
        except:
            clients.remove(client)


def handle_client(client):
    username = client.recv(1024).decode()
    print(f"{username} joined the chat.")

    broadcast(f"[SERVER]: {username} joined the chat.")

    while True:
        try:
            msg = client.recv(1024).decode()
            if not msg:
                break

            clean_old_messages()

            chat.append(Message(username, msg))

            broadcast(f"{username} ({chat[-1].timestamp}): {msg}")

        except:
            break

    client.close()
    clients.remove(client)
    broadcast(f"[SERVER]: {username} left the chat.")
    print(f"{username} disconnected.")


def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("0.0.0.0", 5000))  # listen on ALL network interfaces
    server.listen()

    print("Server running on port 5000...")

    while True:
        client, addr = server.accept()
        clients.append(client)
        print(f"Connection from {addr}")

        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()


if __name__ == "__main__":
    main()
