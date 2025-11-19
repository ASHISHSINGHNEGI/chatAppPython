import time

# -------------------------------
# User and Message Classes
# -------------------------------
class User:
    def __init__(self, username):
        self.username = username
        self.created_at = time.time()

class Message:
    def __init__(self, user, text):
        self.user = user
        self.text = text
        self.timestamp = time.time()


# -------------------------------
# Chat Logic
# -------------------------------
chat = []  # global message store


def clean_old_messages():
    """Remove messages older than 60 seconds."""
    global chat
    now = time.time()
    chat = [msg for msg in chat if now - msg.timestamp <= 60]


def show_chat():
    """Display chat after cleaning."""
    clean_old_messages()

    if not chat:
        print("\n--- Chat is empty (or messages expired) ---\n")
        return

    print("\n--------- Chat Messages ---------")
    for msg in chat:
        print(f"{msg.user} ({msg.timestamp}): {msg.text}")
    print("---------------------------------\n")


# -------------------------------
# Main Program
# -------------------------------
def main():
    print("=== Simple Python Chat App ===")
    username = input("Enter your username: ").strip()
    user = User(username)

    print("\nType your messages below.")
    print("Commands:")
    print("   /view  → show chat")
    print("   /exit  → quit")
    print("---------------------------------\n")

    while True:
        text = input("> ").strip()

        if text == "/exit":
            print("Goodbye!")
            break

        elif text == "/view":
            show_chat()
            continue

        elif text == "":
            continue

        # Normal message
        msg = Message(user.username, text)
        chat.append(msg)


if __name__ == "__main__":
    main()
