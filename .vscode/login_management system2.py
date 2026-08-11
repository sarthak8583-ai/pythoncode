print('=====================LOGIN SYSTEM==================')
print()
correct_user='neo'
correct_pass='Cyber@123'
def login(username,password):
    if username.lower()==correct_user and password== correct_pass:
        print('login successful')
        return choice()
    elif username.lower()!= correct_user :
        return('invalid Username')
    elif password!= correct_pass :
        return('invalid Password')
    else :
        return('Access Denied ')
def choice():
    while True :
        print("WELCOME NEO","\n","1.VIEW PROFILE",'\n',"2.CHANGE PASSWORD","\n",'3.LOGOUT')
        user = int(input('enter your choice : '))
        if user == 1 :
               view_profile()
        elif user == 2 :
               change_Password()
        elif user == 3 :
               print('LOGGING OUT ........')
               main()  
        else :
               print("invalid choice")
def view_profile():
    print('Viewing Profile')
    print()
    print('Name: Leo Thakur ')
    print('Age:18')
    return('LIFE DEPENDS ON KARMA')
    
def change_Password():
     global correct_pass
     print('Changing Password')
     print()
     new_pass = input('Enter the New Password :')
     correct_pass = new_pass
     print('New Password:',correct_pass)

def main():
     user = input('Enter the username :').strip()
     password = input('Enter the password :').strip()
     print(login(user,password))
     
     
     
user = input('Enter the username :').strip()
password = input('Enter the password :').strip()
print(login(user,password))
print(correct_pass)