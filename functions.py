from colorama import Style

def def_length(length=-1):
    while type(length) != int or not 5 <= length <= 20:
        length = int(input(Style.BRIGHT + "What length / How many characters?" + Style.RESET_ALL + " (Between 5 and 20)\n--> "))
        return length


def def_upper(upper=-1):    
    while type(upper) != bool:
        upper = input(Style.BRIGHT + "Uppercase letters?" + Style.RESET_ALL + " Y/N\n--> ")
        if upper.lower() in ["o", "oui", "ou", "yes", "y"]:
            upper = True
            return upper
        elif upper.lower() in ["n", "non", "no", ""]:
            upper = False
            return upper
        else:
            print("You need to answer Yes or No.")
            upper = -1

def def_lower(lower=-1):
    while type(lower) != bool:
        lower = input(Style.BRIGHT + "Lowercase letters?" + Style.RESET_ALL + " Y/N\n--> ")
        if lower.lower() in ["o", "oui", "ou", "yes", "y"]:
            lower = True
            return lower
        elif lower.lower() in ["n", "non", "no", ""]:
            lower = False
            return lower
        else:
            print("You need to answer Yes or No.")
            lower = -1

def def_spe_char(spe_char=-1):
    while type(spe_char) != bool:
        spe_char = input(Style.BRIGHT + "Special characters?" + Style.RESET_ALL + " Y/N\n--> ")
        if spe_char.lower() in ["o", "oui", "ou", "yes", "y"]:
            spe_char = True
            return spe_char
        elif spe_char.lower() in ["n", "non", "no", ""]:
            spe_char = False
            return spe_char
        else:
            print("You need to answer Yes or No.")
            spe_char = -1

def def_nb(nb=-1):
    while type(nb) != bool:
        nb = input(Style.BRIGHT + "Numbers?" + Style.RESET_ALL + " Y/N\n--> ")
        if nb.lower() in ["o", "oui", "ou", "yes", "y"]:
            nb = True
            return nb
        elif nb.lower() in ["n", "non", "no", ""]:
            nb = False
            return nb
        else:
            print("You need to answer Yes or No.")
            nb = -1

if __name__ == "__main__":
    print("You executed the wrong file. Launch the main.py file.")