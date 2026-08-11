pass_word= input("Enter the password:")
has_upper = False
has_lower = False
has_number = False
has_special_character = False
for ch in pass_word:
   if 'A' <= ch <= 'Z':
      has_upper = True
   elif 'a'<= ch <= 'z' :
      has_lower = True  
   elif '0'<= ch <= '9' :
      has_number = True 
   else :
      has_special_character= True
if len(pass_word) >= 8 and has_upper and has_lower and has_number and has_special_character :
   print('Very Strong Password')
elif len(pass_word) >= 8 and has_upper and has_lower and has_number :
   print('Strong Password')
else :
   print('Weak Password')      