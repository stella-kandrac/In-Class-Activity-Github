# Stella Kandrac, 000364626

def check_login(username, password):
    return username == "student" and password == "python123"

username = input("Enter username: ")
password = input("Enter password: ")

if check_login(username, password):
    print("Login Successful!")
else:
    print("Acess Denied")
