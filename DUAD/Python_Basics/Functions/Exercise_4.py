def invert_string(my_string):
    inverted = ""
    for letter in range(len(my_string)-1,-1,-1):
        inverted = inverted + my_string[letter]
    return inverted
    

def main():
    new_string = input("Ingresa una string: ")
    print("Esta es tu string invertida:", invert_string(new_string))


main()


