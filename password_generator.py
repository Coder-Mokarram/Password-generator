# password generator program

import string
import secrets       # better than random 

def contains_uppercase(password:str)-> bool:
    for char in password:
        if char.isupper():
            return True
    return False
# This function contain uppercase if uppercase not return False
# ex. "Hello123" ✅ , if "hello123" ❌
def contains_symbols(password:str)-> bool:
    for char in password:
        if char in string.punctuation:
            return True
    return False
# This function contain symbols if password not contain symbol return False
# ex. "Hello@123" ✅ , if "Hello123" ❌
def generate_password(length:int, symbols:bool, uppercase:bool)-> str:
    combination:str =string.ascii_lowercase + string.digits
    if symbols:
        combination += string.punctuation
    if uppercase:
        combination += string.ascii_uppercase
    combination_length = len(combination) 
    new_password :str = ''
    for _ in range(length):
        new_password += combination[secrets.randbelow(combination_length)]
    return new_password
if __name__ == '__main__':
    for i in range(1,6):
        new_pass = generate_password(length=10,symbols=True,uppercase=False)
        specs = f'U:{contains_uppercase(new_pass)}, S:{contains_symbols(new_pass)}'
        print(f"{i} -> {new_pass} ({specs})")   