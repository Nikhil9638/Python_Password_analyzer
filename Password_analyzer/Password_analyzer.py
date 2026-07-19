import string
def count_uppercase(password):
    uppercase=0
    for ch in password: 
        if ch.isupper():
            uppercase+=1
    return uppercase        
def count_lowercase(password):
    lowercase=0
    for ch in password: 
        if ch.islower():
            lowercase+=1
    return lowercase
def count_digit(password):
    digit=0
    for ch in password: 
        if ch.isdigit():
            digit+=1
    return digit
def count_special(password):
    special=0
    for ch in password: 
        if ch in string.punctuation:
            special+=1
    return special

def password_strength(password):
    if len(password) >=8 and any(ch.isupper() for ch in password) and any(ch.islower() for ch in password) and any(ch.isdigit() for ch in password) and any(ch in string.punctuation for ch in password):
        return "Strong"
    else:
        return "Weak"

password = input("Enter a password:")
password_length = len(password)
uppercase = count_uppercase(password)
lowercase = count_lowercase(password)
digit = count_digit(password)
special = count_special(password)
strength = password_strength(password)
print("===========================")
print("Password Report")
print("===========================")
print("Password Length : ",password_length)
print("Uppercase       : ",uppercase)
print("Lowercase       : ",lowercase)
print("Digits          : ",digit)
print("Special Chars   : ",special)
print("Strength        : ",strength)
