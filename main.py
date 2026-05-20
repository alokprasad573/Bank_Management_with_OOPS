import json
import random
import string
from pathlib import Path



class Bank():
    database = Path('./data.json')
    data = []
    
    try:
        if Path(database).exists():
            with open(database, 'r') as file:
                data = json.loads(file.read())
                file.close()
        else:
            print("No such file exists.")
            
            
    except Exception as err:
        print(f"An exception occures as {err}")
        
    @classmethod  
    def __update(cls):
        with open(cls.database, 'w') as fs:
            fs.write(json.dumps(Bank.data))
    
    @staticmethod
    def __genearteAccountNumber():
        aplha = random.choices(string.ascii_letters, k = 3)
        numbers = random.choices(string.digits, k =  3)
        spchar = random.choices("!@#$%^&*", k = 1)
        
        id = aplha + numbers + spchar
        random.shuffle(id)
        return "".join(id)
        
    # create account
    def createAccount(self):
        info= {
            "name" : input("Enter your name : "),
            "age" : int(input("Tell your age : ")),
            "email" : input("Tell your email : "),
            "pin" : int(input("Create your pin (only 4 digits) : ")),
            "account_number" : Bank.__genearteAccountNumber(),
            "balance" : 0
        }

        if info['age'] < 18 or len(str(info['pin'])) != 4:
            print("Sorry you cannot create your account.")
        else: 
            print("Account has been Successfully")
            
            for i in info:
                print(f"{i} : {info[i]}")
            print("Please note down your account number.")
            Bank.data.append(info)
            Bank.__update()
            
    # deposite money
    def depositeMoney(self):
        acc_num = input("Enter Your Account Number : ")
        pin = int(input("Enter Pin : "))
        
        userdata = {}
        for i in Bank.data:
            if i.get("account_number") == acc_num:
               if i.get("pin") == pin:
                    userdata = i
                    break
               else:
                   print("Incorrect Pin")
                   break
                
        
        if userdata == False:
            print("Invalid Details.")
        else:
            amoumnt = int(input("Enetr amount to deposite. : "))
            if amoumnt > 10000 or amoumnt < 0:
                print("You can only deposite amount only upto 10000")  
            else:
                userdata['balance'] += amoumnt  
                Bank.__update()
                print("Amount deposited successfully")
                
                   
    # withdraw money
    def withdrewMoney(self):
        acc_num = input("Enter Your Account Number : ")
        pin = int(input("Enter Pin : "))
        
        userdata = {}
        for i in Bank.data:
            if i.get("account_number") == acc_num:
                if i.get("pin") == pin:
                    userdata = i
                    break
                else:
                    print("Incorrect Pin")
                    break
                
        if userdata == False:
            print("Invalid Details.")
        else:
            amoumnt = int(input("Enetr amount to deposite. : "))
            if amoumnt > 10000 or amoumnt < 0:
                print("You can only withdraw amount only upto 10000")  
            else:
                userdata['balance'] -= amoumnt  
                Bank.__update()
                print("Amount withdrawn successfully")
    
    # ShowDetails
    def showDetails(self):
        acc_num = input("Enter Your Account Number : ")
        pin = int(input("Enter Pin : "))
        
        userdata = {}
        for i in Bank.data:
            if i.get("account_number") == acc_num:
                if i.get("pin") == pin:
                    userdata = i
                    break
                else:
                    print("Incorrect Pin")
                    break
                
        if userdata == False:
            print("Invalid Details.")
        else:
            print(f"\n")
            for key in userdata:
                print(f"{key} : {userdata[key]}")
        
    # UpdateDetails        
    def updateDetails(self):
        acc_num = input("Enter Your Account Number : ")
        pin = int(input("Enter Pin : "))
        
        userdata = {}
        for i in Bank.data:
            if i.get("account_number") == acc_num:
                if i.get("pin") == pin:
                    userdata = i
                    break
                else:
                    print("Incorrect Pin")
                    break
                
        if userdata == False:
            print("Invalid Details.")
        else:
            print("Press 1 for to change name.")
            print("Press 2 for to change Pin.")
            print("Press 3 for to change email.")
            
            option = int(input("Enter your option :- "))
            
            if option == 1:
                newname = input("Enter your new name :- ")
                userdata['name'] = newname
                print("Name updated successfully")
                Bank.__update()
                
            if option == 2:
                newpin = int(input("Enter your new pin :- "))
                userdata['pin'] = newpin
                print("Pin updated successfully")
                Bank.__update()
                
            if option == 3:
                newemail = input("Enter your new email :- ")
                userdata['email'] = newemail
                print("Email updated successfully")
                Bank.__update()
            
    # DeleteAccount    
    def deleteAccount(self):
        acc_num = input("Enter Your Account Number : ")
        pin = int(input("Enter Pin : "))
        
        userdata = {}
        for i in Bank.data:
            if i.get("account_number") == acc_num:
                if i.get("pin") == pin:
                    userdata = i
                    break
                else:
                    print("Incorrect Pin")
                    break
                
        if userdata == False:
            print("Invalid Details.")
        else:
            Bank.data.remove(userdata)
            Bank.__update()
            print("Account deleted successfully")
                
                
                
                
            
            
            


user = Bank()
print("Press 1 for creating an account.")
print("Press 2 for deposite money in the bank.")
print("Press 3 for withdrwaing the money.")
print("Press 4 for details.")
print("Press 5 for updating the details.")
print("Press 6 for deleting your account.")

check = int(input("Tell your response :-"))

if check == 1:
    user.createAccount()
    
if check == 2:
    user.depositeMoney()
    
if check == 3:
    user.withdrewMoney()
    
if check == 4:
    user.showDetails()
    
if check == 5:
    user.updateDetails()

if check == 6:
    user.deleteAccount()