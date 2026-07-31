def measure_word(my_list, word_length):
    new_list = []
    for element in my_list:
        if len(element) > word_length:
            new_list.append(element)
    return new_list

def main():
    user_list = []
    number_of_words = int(input("Cuantas palabras ingresaras en tu lista? "))
    for number in range(number_of_words):
        user_word = input(f"Ingresa la palabra {number + 1}: ")
        user_list.append(user_word)

    word_number = int(input("Longitud de palabras: "))

    print("Esta es tu lista de palabras: ", user_list)
    print("Esta es tu lista filtrada: ", measure_word(user_list, word_number))

main()

