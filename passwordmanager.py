# Fernet is used to encrypt (lock) and decrypt (unlock) passwords
from cryptography.fernet import Fernet


def write_key():
    
    key = Fernet.generate_key()
  
    with open("key.key", "wb") as key_file:
        key_file.write(key)
    print("A new key has been generated and saved as key.key")

#write_key()


def load_key():
    return open("key.key", "rb").read()


# mpwd = input("Enter your password: ")
key = load_key()
fer = Fernet(key)

def view():
    try:
        with open("passwords.txt", "r") as f:
            for line in f.readlines():   
                data = line.rstrip().split("|")
                account = data[0]   
                encrypted_pwd = data[1]   

                # Decrypt the password
                password = fer.decrypt(encrypted_pwd.encode()).decode()

                print("Account:", account, "| Password:", password)

    except FileNotFoundError:
        print("No passwords saved yet!")

# Function to add a new password
def add():
    name = input("Enter the name of the account: ")   
    pwd = input("Enter your password: ")             

    with open("passwords.txt", "a") as f:
        encrypted_pwd = fer.encrypt(pwd.encode()).decode()
        f.write(name + "|" + encrypted_pwd + "\n")

    print("Password saved successfully!")

# Main program loop
while True:
    mode = input("Would you like to 'view' passwords, 'add' a password, or 'q' to quit? ").lower()

    if mode == "q":
        print("Goodbye!")
        break   # exit the loop/program

    elif mode == "view":
        view()

    elif mode == "add":
        add()

    else:
        print("Invalid option. Please type 'view', 'add', or 'q'.")