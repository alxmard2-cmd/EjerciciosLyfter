def order_string(my_string):
    my_list = []
    word = ""
    new_word = ""
        
    for letter in range(0, len(my_string)):
            if my_string[letter] != "-":
                word += my_string[letter]

            else:
                my_list.append(word)
                word = ""
    if word:
        my_list.append(word)

    my_list.sort()

    for index in range(len(my_list)):
        new_word += my_list[index]
        if index < len(my_list)-1:
            new_word += "-"
        
    return new_word


def main():
    user_string = input("Ingresa las palabras separadas por un guion: ")
    new_string = order_string(user_string)
    print (new_string)

main()

    
