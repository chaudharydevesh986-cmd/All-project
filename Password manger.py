import random
import string

passwords = {}

# load exiting password file
try:
    with open("passwords.txt","r") as file:
        for line in file:
            website , pwd = line.strip().split(":")
            passwords[website] = pwd
except:
    pass
def Generate_password():
    Chars = string.ascii_letters + string.digits + "!@#$%&"
    passwords = "".join(random.choice(Chars) for _ in range(8))

while True:
    print("\n-----Personal Password-----")
    print("1.Save passwords")
    print("2.View passwords")      
    print("3.Generate passwords")
    print("4.Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        site = input("Enter website: ")
        pwd = input("Enter password: ")

        passwords[site] = pwd

        with open ("passwords.txt","a") as file:
            file.write(f"{site}:{pwd}\n")
        
        print("Saved!")

    elif choice == "2":
        if not passwords:
            print("No Data")
        else:
            for site,pwd in passwords.items():
                print(site,":",pwd)

    elif choice == "3":
        print("Generated passwords",Generate_password())

    elif choice == "4":
        print("ok bye..")
        break
    else:
        print("In-valid input")
            
      
                                 

