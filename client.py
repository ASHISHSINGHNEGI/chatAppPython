import socket
import threading


def receive_messages(client):
    while True:
        try:
            msg = client.recv(1024).decode()
            print(msg)
        except:
            print("Disconnected from server.")
            client.close()
            break


def main():
    username = input("Enter your username: ")

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server_ip = input("Enter server IP: ")
    client.connect((server_ip, 5000))

    client.send(username.encode())

    thread = threading.Thread(target=receive_messages, args=(client,))
    thread.start()

    while True:
        msg = input("")
        if msg == "/exit":
            client.close()
            break
        client.send(msg.encode())


if __name__ == "__main__":
    main()
