"""

A simple command-line file encryption tool that secures files in the local directory

Features:
User authentication
File encryption and decryption
Session activity logging

References:
https://www.tutorialspoint.com/cryptography_with_python/cryptography_with_python_xor_process.htm
"""
#Imports
import datetime
import time
import sys
import hashlib
import os


credentials = "credentials.txt"
file_locker_log = "file_locker_log.txt"
file_locker_ext = ".boomPKG"
lockerKey = 86
test_folder = "vault"

#Encrypt binary data
def encrypt_with_xor(data, key):
    return bytes([b ^ key for b in data])

#The current session
def current_session():
    session_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(file_locker_log, "a") as file:
        file.write("\n")
        file.write(f"==== {session_time} ====\n")
#Function to be called in order to write our logs
def log_writer(message):
    with open(file_locker_log, "a") as file:
        file.write(f"{message}\n")

#Interactive animation idk why i add this
def splash_screen():
    art = r"""
========================================================================================================
=        ======  =========  ======================  ==========================  ========================
=  ============  =========  ======================  ==========================  ========================
=  ============  =========  ======================  ==========================  =============  =========
=  ========  ==  ===   ===  =========   ====   ===  =  ===   ===  =   ========  ========  ==    ===   ==
=      ========  ==  =  ==  ========     ==  =  ==    ===  =  ==    =  =======  =============  ===  =  =
=  ========  ==  ==     ==  ========  =  ==  =====   ====     ==  ============  ========  ===  ===     =
=  ========  ==  ==  =====  ========  =  ==  =====    ===  =====  ============  ========  ===  ===  ====
=  ========  ==  ==  =  ==  ========  =  ==  =  ==  =  ==  =  ==  ============  ========  ===  ===  =  =
=  ========  ==  ===   ===        ===   ====   ===  =  ===   ===  ============        ==  ===   ===   ==
========================================================================================================
    """
    print(art)

    welcomeMessage = "Initializing FileLocker Lite"

    for char in welcomeMessage:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.1)
    print("\n")
    spin_anim()

def spin_anim():
    spin = ["|", "/", "-", "\\"]
    for char in range(10):
        for frame in spin:
            sys.stdout.write(frame)
            sys.stdout.flush()
            time.sleep(0.1)
            sys.stdout.write("\b")
    #print("[DEBUG] Done!")
#clears the screen make it look professional???
def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")
#hashes our pass ***NOT SECURE AT ALL***
def hash_user(password):
    return hashlib.sha256(password.encode()).hexdigest()
#authenticate our user ***AGAIN NOT SECURE AT ALL***
def user_auth():
    passTries = 3

    if not os.path.isfile(credentials):
        print("[DEBUG] File not found, creating new file...\n")
        userName = input("Username: ")
        userPass = input("Password: ")

        pass_hash = hash_user(userPass)

        with open(credentials, "w") as file:
            file.write(userName + "\n")
            file.write(pass_hash)
        print("[DEBUG] Account created!\n")

    else:
        print("[DEBUG] Login required...\n")

        with open(credentials, "r") as file:
            storedName = file.readline().strip()
            storedPass = file.readline().strip()

        while passTries > 0:

            userName = input("Username: ")
            userPass = input("Password: ")
            hash_input = hash_user(userPass)

            if userName == storedName and hash_input == storedPass :
                print("[DEBUG] Login successful!\n")
                return
            else:
                passTries -= 1
                print(f"[DEBUG] Login failed... Left Attempts: {passTries}\n")

        print("[DEBUG] Too many Attempts!!. Try again later.")
        exit()
#OUR current menu options
def main_menu():
    while True:
        clear_screen()
        print("========================")
        print("        Options")
        print("========================")
        print("[1] Lock Files")
        print("[2] Unlock Files")
        print("[3] Logs")
        print("[4] Exit")
        print("========================")

        userChoice = input("Enter your choice: ")

        if userChoice == "1":
            file_encrypt()
        elif userChoice == "2":
            decrypt_files()
        elif userChoice == "3":
            view_logs()
        elif userChoice == "4":
            break
        else:
            print("Invalid Choice!")
            input("Press ENTER to continue...")

#WE use this fuction to encrypt or files
def file_encrypt():
    print("[DEBUG] Encrypting Files...\n")

    if not os.path.isdir(test_folder):
        print("[DEBUG] Folder not found...\n")
        return

    for filename in os.listdir(test_folder):
        file_path = os.path.join(test_folder, filename)
        #We want to skip already encrypted files
        if filename.endswith(file_locker_ext):
            continue
        if os.path.isfile(file_path):
            with open(file_path, "rb") as file:
                file_data = file.read()

                encrypted_data = encrypt_with_xor(file_data, lockerKey)

                new_file_path = file_path + file_locker_ext

                with open(new_file_path, "wb") as file:
                    file.write(encrypted_data)

            try:
                os.remove(file_path)
                log_writer(f"Encrypted File: {filename}")
            except PermissionError:
                print(f"[WARNING] Could not delete {filename} Reason: File in use.")
                log_writer(f"Failed to encrypt: {filename}")
                continue

    print("[DEBUG] Files Encrypted!\n")
    input("Press ENTER to return to menu.")
#WE use this one to decrypt them
def decrypt_files():
    print("[DEBUG] Decrypting Files...\n")

    if not os.path.isdir(test_folder):
        print("[DEBUG] Folder not found...\n")
        return

    for filename in os.listdir(test_folder):
        file_path = os.path.join(test_folder, filename)
        if filename.endswith(file_locker_ext):
            with open(file_path, "rb") as file:
                file_data = file.read()

            decrypted_data = encrypt_with_xor(file_data, lockerKey)
            original_name = file_path[: -len(file_locker_ext)]

            try:
                with open(original_name, "wb") as file:
                    file.write(decrypted_data)

                os.remove(file_path)
                log_writer(f"Decrypted File: {filename}")
            except PermissionError:
                print(f"[WARNING] Could not delete {filename} Reason: File in use.")
                log_writer(f"Failed to decrypt: {filename}")


    print("[DEBUG] Files Decrypted!\n")
    input("Press ENTER to return to menu.")
#view our current logs
def view_logs():
    print("[DEBUG] Viewing Logs...\n")
    print("**Logs are what FileLocker Lite has done on the session!**\n")

    if not os.path.isfile(file_locker_log):
        print("[DEBUG] File not found.\n")
    else:
        print("[DEBUG] Logs found!\n")
        with open(file_locker_log, "r") as file:
            print(file.read())

    input("Press ENTER to return to menu.")
#calls our functions
def main():
    splash_screen()
    time.sleep(2)
    user_auth()
    current_session()
    main_menu()

if __name__ == "__main__":
    main()