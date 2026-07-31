def count_vowels(my_string):
    vowel_counter = 0
    for letter in my_string:
        if letter == 'a' or letter == 'e' or letter == 'i' or letter == 'o' or letter == 'u':
            vowel_counter += 1
    return vowel_counter

def main():
    user_string = input("Ingresa tu palabra o frase: ")
    vowels_number = count_vowels(user_string)
    print(f"Tu string contiene {vowels_number} vocales")

main()


