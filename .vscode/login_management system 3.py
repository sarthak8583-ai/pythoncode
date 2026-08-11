print('=====================LOGIN SYSTEM==================')
print()
correct_user = 'neo'
correct_pass = 'Sarthak123'
def password_checker(password):
     has_upper = False
     has_lower = False
     has_number = False
     has_special_character = False
     for ch in password:
        if 'A' <= ch <= 'Z':
         has_upper = True
        elif 'a'<= ch <= 'z' :
         has_lower = True  
        elif '0'<= ch <= '9' :
         has_number = True 
        else :
         has_special_character= True

     if len(password) >= 8 and has_upper and has_lower and has_number and has_special_character :
       print('Very Strong Password')
       return password
     elif len(password) >= 8 and has_upper and has_lower and has_number :
        print('Strong Password')
        return password
     else :
      print('Weak Password')  
      return None 
        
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
               return main()  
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
     global correct_pass
     user = input('Enter the username :').strip()
     password = input('Enter the password :').strip()
     password_checker(password)
     return(login(user,password))
main()