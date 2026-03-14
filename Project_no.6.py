# password manager project in python programming.
from cryptography.fernet import Fernet
# key + password + text to encrypt = random text 
# random text + key + password = text to encrypt

'''def write_key():
    key = Fernet.generate_key()
    with open("key.key","wb") as key_file:
        key_file.write(key)
write_key()'''

def load_key():
    file = open("key.key",rb)
    key = file.read()
    file.close()
    return key 
pwd = input("What is the master password? ")
key = load_key() + master_pwd.encode()
fer = Fernet(key)

def view():
    with open("passwords.txt",'r') as f:
        for line in f.readlines():
            data = line.rstrip()
            if "|" in data:
                user , passw = data.split("|")
                print("User: "+ user)
                print("Password: "+ fer.decrypt(passw.encode()).decode())
            else:
                print("malformed line in password.txt")
         
def add():
    name = input("Account Name: ")
    pwd = input("Password")

    with open("passwords.txt",'a') as f:
        f.write(name + "|" + (fer.encrypt(pwd.encode())).decode() + "\n")
while True:
    mode = input("Would you like to add new password or view existing ones (view/add) and q to exit the program? ")
    if mode == 'q':
        break
    elif mode == 'view':
       view()
    elif mode == 'add':
        add()
    else:
        print("Invalid mode.")
        continue
