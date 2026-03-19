
def analyze_password(password, min_length=8,require_digit=True):
    vysledky = []
    if len(password) > min_length:
        vysledky.append(True)
    else:
        vysledky.append(False)
    # for char in password:
    if any(char.isdigit() for char in password):
        vysledky. append("obsahuje_cislo")

        # if char.isdigit():
        #     vysledky.append(True)
        # else:
        #     vysledky.append(False)


    if False not in set(vysledky) :
        print("Heslo je silné")
    else:
        print("Heslo neni silné")

analyze_password("fjnjkdjvnfjdf")