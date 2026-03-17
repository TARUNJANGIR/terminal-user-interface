# -*- coding: utf-8 -*-
"""
Created on Fri Mar 13 12:49:03 2026

@author: HP
"""

import os
import getpass


os.system("tput setaf 1")
print("\t\t\t Hey welcome to my TUI thats make life simple")
os.system("tput set af 7")
print("\t\t\t_____________________________________")


"""set password 1234"""

passwd = getpass.getpass("Enter yout password : ")



apass = "1234"
if passwd != apass :
    print("authintication is incorrect")
    exit()
    


print("Where you would like to perform your job (local/remote) :" , end='')
location = input()
print(location)


if location == "remote":
    remoteIP = input("Enter your IP : ")
    

while True:    
    
    print("""Press 1: to see date
    press 2: to check cal
    press 3: config web server
    press 4: to creatre user
    press 5: create file
    press 6: to setup n/w
    press 7: to exit""")
          
          
          
    print("Enter your choice : ", end="")
    ch=input()
    print(ch)
          
         
    if location == "local":
        if int(ch) == 1:
            os.system("date")
        elif int(ch) == 2:
            os.system("cal")
        elif int(ch) == 3:
            os.system("yum install httpd")
        elif int(ch) == 4:
            print("can you please enter user name: ", end ='')
            create_user = input()
            os.system("useradd {} ".format(create_user))
        elif int(ch) == 5:
            os.system("date")
        elif int(ch) == 6:
            os.system("date")
        elif int(ch) == 7:
            exit()
        else:
            print("option not supported")
        input("Enter to continue...")
        os.system("clear")   
            
    elif location == "remote":
        if int(ch) == 1:
            os.system("ssh {0} date".format(remoteIP))
        elif int(ch) == 2:
            os.system("ssh {0} cal".format(remoteIP))
        elif int(ch) == 3:
            os.system("ssh {0} yum install httpd".format(remoteIP))
        elif int(ch) == 4:
            print("can you please enter user name: ", ent ='')
            create_user = input()
            os.system("ssh {0} useradd {1} ".format(remoteIP, create_user))
        
        elif int(ch) == 5:
            os.system("date")
    
            os.system("date")
        elif int(ch) == 6:
            os.system("date")
        elif int(ch) == 7:
            exit()
        else:
            print("option not supported")

        input("Enter to continue...")
        os.system("clear")   
                    
        
    else:
        print("location doesen't support")
        
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
