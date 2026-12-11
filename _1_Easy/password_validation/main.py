# to check the validity of the password
# min 7 characters 
# max 20 characters
# at least 1 letter between [a-z] and 1 letter between[A-Z]
# at least one number
# atleast 1 character from [$#@!]

import re

pwd = input("Enter the password : ")
pwd_len = len(pwd)

is_valid = False

while True :
    if pwd_len < 7 or pwd_len > 20 :
        break
    elif not re.search('[A-Z]' , pwd) : # if pwd has no [A-Z] then search return none and not(none) = True and break and still is_valid = False
        break
    elif not  re.search('[a-z]' ,pwd) :
        break
    elif not re.search('[0-9]' , pwd) :
        break
    elif not re.search('[$#@!]',pwd) : #if any of these become true then is_valid = true
        break
    else:
        is_valid = True
        break
if is_valid :
    print("password is valid")
else :
    print("invalid password")