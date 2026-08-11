def login(username,password):
    if username.lower()=="neo"and password=="Cyber@123":
        return('login successful')
    elif username.lower()!='neo' :
        return('invalid Username')
    elif password!="Cyber@123" :
        return('invalid Password')
    else :
        return('Access Denied ')
user = input('Enter the username :').strip()
password = input('Enter the password :').strip()
print(login(user,password))