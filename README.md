# 🔐 Password Manager

A simple yet secure **Password Manager** built in **Python** that allows users to **store, encrypt, and retrieve passwords** safely using the `cryptography` library.  
This project focuses on **data security, encryption, and authentication** — providing a practical demonstration of secure credential management.

---

## 🚀 Features

- 🔑 **Secure Encryption** — All passwords are encrypted using Fernet (symmetric encryption).  
- 👤 **Master Password** — Access to stored credentials is protected with a master key.  
- 💾 **Local Storage** — Encrypted credentials are saved securely in a local file.  
- 🧩 **Add & View Mode** — Easily add new credentials and retrieve stored ones.  
- ⚠️ **Error Handling** — Handles invalid tokens, missing files, and incorrect decryption gracefully.  
- 🧠 **Beginner-Friendly Code** — Simple, readable, and modular structure for easy understanding.

---

## 🛠️ Tech Stack

- **Language:** Python 3  
- **Libraries:**  
  - `cryptography` — for encryption & decryption  
  - `os` — for file operations  
  - `getpass` — for hidden master password input  

---

## 🧩 How It Works

1. **Key Generation**  
   - The program generates a secure encryption key (`key.key`) if it doesn’t exist.  
2. **Master Password**  
   - The key is used to encrypt/decrypt user passwords, acting as a “master key.”  
3. **Add Mode**  
   - User inputs the account name, username, and password — all are encrypted and saved to `passwords.txt`.  
4. **View Mode**  
   - Decrypts and displays stored credentials in a secure readable format.

---

## 💻 Usage

### 1️⃣ Install dependencies
```bash
pip install cryptography

2️⃣ Run the script
python passwordmanager.py

3️⃣ Choose an option
Would you like to add a new password or view existing ones?
(add/view) or q to quit

📁 File Structure
Password-Manager/
│
├── passwordmanager.py    # Main application file
├── key.key               # Encryption key file (auto-generated)
├── passwords.txt         # Encrypted password storage
└── README.md             # Documentation


⚙️ Example Output
Would you like to add a new password or view existing ones? (add/view) view
Enter master password:
---------------------------------
Website: Gmail
Username: sidrah123
Password: ********
---------------------------------

🧠 Concepts Learned
Symmetric Encryption using cryptography.fernet
Secure key management
File I/O operations
Exception handling in Python
Designing command-line interfaces

🌟 Future Enhancements
Integrate a password strength checker
Include a random password generator
Switch to SQLite database for storage
Add auto-lock and timeout functionality