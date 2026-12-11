def add() :
    name = input("Enter Username : ")
    password = input ("Enter password : ")
    with open("passwords.txt", "a") as f :
        # f.write(name + "|" + password )
        f.write(name + "|" + password + "\n")

def view() :
    with open("passwords.txt" , "r") as f :
        for line in f.readlines() :
            # print(line)
            # print(line.rstrip())
            data = line.rstrip()
            username , password = data.split("|") #gives  a list of strings as we used split() method
            print("username : " + username + " | password :" + password)


while True :
    mode  = input("Would You Like to like to add a new passsword(Enter add) or view existing passwords (Enter view) or Quit (Enter quit) :")
    
    if mode.lower() == "quit" :
        break
    elif mode.lower() == "add" :
        add()
    elif mode.lower() == "view" :
        view()
    else :
        print("Invalid Mode:( Please Try Again")
