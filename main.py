import time
import random
i=0
user__name=['ali2','parsa','mohamad22y6']
password=['paqwe12','23','mj7878j']
phon_number=['1','090262','091726']
a=input('login=1/register=2/forgot password=3:').lower()
if a=='2':
    name=input('Enter a name:')
    phon=input('Enter a phon number:')
    pas=input('Enter a password:').lower()
    passw=input('Enter password:').lower()
    if pas==passw:
        user__name.append(name)
        password.append(passw)
        phon_number.append(phon)   
    else:
        print('Try from the beginning')
elif a=='1':
    user_name=input('Enter a name:')
    pass1=input('Enter a password:')
    index=user__name.index(user_name)
    if user_name in user__name and pass1 in password and pass1==password[index]:
        print('wlcom') 
        i=0
    elif user_name not in user__name or pass1 not in password:
         while True:
          i=i+1
          print('tray again')
          name_=input('Enter a name:').lower()
          pas_=input('Enter a password:').lower()
          if i==2:
           print('incorrect')
           time.sleep(30)
elif a=='3':
   phon_number1=input('Enter a phon number:')
   if phon_number1 in phon_number :
    while True:
        pi=random.randint(1000,9999)
        print(pi)
        cod=int(input('Enter a cod:'))
        if cod==pi:
          zx=input('enter the new password')
          if zx in password:
           print('the password is a duplicate;please try again')
           break
          else:
           u=phon_number.index(phon_number1)
           password.pop(u)
           password.append(zx)
           print('saved')
           break
        elif cod!=pi:
          print('the code is incorrect')
          cod12=input('new code?(yes/no):').lower()
          if cod12=='no':
              break
          elif cod12=='yes':
              j=random.randint(1000,9999)
              print(j)
              sw=int(input('Enter a cod:'))
              if sw!=j:
                print('incorrect')
              elif sw==j:
               print('saved')
               break
   else:
     print('phon number does not exist')
else:
   print('you entered an incorrect expression;please try again')
          
      
                            
           
              

            


           
        


     
     

 

    
    
    
    
        
