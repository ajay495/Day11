import re
def validat_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(pattern, email))

def validat_pass(password):
    pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@#$%^&+=!]).{8,}$'
    return bool(re.match(pattern, password))

def validat_num(number):
    return len(number)==10 and number.isdigit()

email = input('Enter your email: ')
print(validat_email(email))
validat_email(email)

password = input('Enter your password: ')
print(validat_pass(password))
validat_pass(password)

number = input('Enter your number: ')
print(validat_num(number))
validat_num(number)