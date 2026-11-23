name = input("Your name : ")
password = input("Password (secret) : ")


password_length = len(password)
hidden_password = "*" * password_length
print(f"Hi {name}, your password {hidden_password} is {password_length} character long")
