import re

def password_strengh_checker(password):
  
  if len(password) < 8:
    return "Weak: Password must be at least 8 characters long."
    
  if not any (char.isdigit() for char in password):
    return "Weak: Password must include at least one number." 
  
  if not any (char.isupper() for char in password):
    return "Weak: Password must include at least one uppercase letter."
    
  if not any (char.islower() for char in password):
    return "Weak: Password must include at least one lowercase letter."
  
  if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
    return "Medium: Add special characters to make your password stronger."
    
  return "Your password is strong and secure"
  

def password_checker():
  print("welcome to password checker tool")
 
  while True:
    password = input("\nEnter your password (or type 'exit' to quit): ")
    
    if password.lower() == "exit":
      print("Thank you for using the Password Strength Checker! Goodbye!")
      break
    
    result = password_strengh_checker(password)
    print(result)
    
    
if __name__== "__main__":
  password_checker()
      
    
    
    
    
