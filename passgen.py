import string
import secrets


def generate_password(length):
    characters = string.ascii_letters + string.digits +string.punctuation
    one_char = secrets.choice(characters)
    password = ""
    for i in range(length):
        password += secrets.choice(characters)
    return password

length  = int(input("Enter the length of the password: "))
print(generate_password(length))