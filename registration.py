import re
import hashlib

def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)

def validate_password(password):
    pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@#$%^&+=!]).{8,}$'
    return re.match(pattern, password)

def validat_num(number):
    return len(number)==10 and number.isdigit()
def generate_hash(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(name, email,number, password):
    if not validate_email(email):
        print("Invalid email format")
        return

    if not validate_password(password):
        print("Weak password")
        return
    if not validat_num(number):
        print("Invalid number")
    hashed_password = generate_hash(password)

    user = {
        "name": name,
        "email": email,
        "number": number,
        "password": hashed_password
    }

    print("User registered successfully!")
    print("Name:", user["name"])
    print("Email:", user["email"])
    print("Number:", user["number"])
    print("Hashed Password:", user["password"])


name = input("Enter Name: ")
email = input("Enter Email: ")
number = input("Enter number: ")
password = input("Enter Password: ")

register_user(name, email, number, password)