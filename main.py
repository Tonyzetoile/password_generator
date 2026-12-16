############################################
###      Random password generator       ###
###                                      ###
###              By Anthony              ###
###                                      ###
###                  V1                  ###
############################################

import pyperclip, secrets, string
from colorama import Style

# functions.py file importation
from functions import *

# For Colorama, if you want the autoreset:
# init(autoreset=True)

# Beginning of the program
password = ""

length = def_length()
upper = def_upper()
lower = def_lower()
spe_char = def_spe_char()
nb = def_nb()

# while 1 of the 4 attributes is not chosen
while not upper and not lower and not spe_char and not nb:
    choice = -1
    while type(choice) != int or choice not in [1, 2, 3, 4]:
        choice = int(input("You need to " + Style.BRIGHT + "choose" + Style.RESET_ALL + " at least 1 of the 4 attributes (1, 2, 3 or 4):" + Style.BRIGHT + "\n1. Uppercase letters\n2. Lowercase letters\n3. Special characters\n4. Numbers" + Style.RESET_ALL + "\n--> "))
    if choice == 1:
        upper = def_upper()
    elif choice == 2:
        lower = def_lower()
    elif choice == 3:
        spe_char = def_spe_char()
    elif choice == 4:
        nb = def_nb()

# Adding elements that meet the selected criteria to a large string
final = ""
if upper:
    final += string.ascii_uppercase
if lower:
    final += string.ascii_lowercase
if spe_char:
    final += string.punctuation
if nb:
    final += string.digits

# Password creation
while len(password) != length:
    password += secrets.choice(final) # Adding a character in the password

print(password)

pyperclip.copy(password)
print("Password copied!")