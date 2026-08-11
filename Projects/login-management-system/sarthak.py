def login(username):
    if username.upper() == 'NEO':
        return("Welcome Neo")
    else:
        return("Access Denied")
user = input('enter the username :').strip()
print(login(user))        