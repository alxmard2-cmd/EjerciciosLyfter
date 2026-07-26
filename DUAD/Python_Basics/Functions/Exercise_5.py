def check_for_uppercase_lowercase(my_string):
    letter = 0
    upper = 0
    lower = 0

    for letter in range(0, len(my_string)):
        if "A" <= my_string[letter] <= "Z":
            upper += 1
        elif "a" <= my_string[letter] <= "z":
            lower += 1
    
    print(f"Hay {upper} mayusculas y {lower} minusculas")


def main():
    new_string = input("Ingresa una string: ")
    check_for_uppercase_lowercase(new_string)

main()