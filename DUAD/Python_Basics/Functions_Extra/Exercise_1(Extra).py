def counter_of_characters(my_string, my_character):
    counter = 0
    for letter in my_string:
        if my_character == letter:
            counter += 1

    return print(f"El caracter {my_character} aparece {counter} veces")


def main():

    user_string = input("Ingresa el texto: ")
    user_character = input("Ingresa el caracter que deseas buscar: ")
    counter_of_characters(user_string, user_character)


main()
        
