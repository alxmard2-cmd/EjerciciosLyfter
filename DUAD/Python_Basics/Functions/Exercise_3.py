def sum_numbers_in_list(my_list):
    result = 0
    for element in my_list:
        result = result + element
    return result


def main():
    my_list = []
    number_of_elements = int(input("Cuantos numeros ingresaras en la lista? "))

    for index in range(number_of_elements):
        new_element = int(input(f"Ingresa el elemento {index+1}: "))
        my_list.append(new_element)

    print(f"Esta es tu lista: {my_list}")
    sum_of_elements = sum_numbers_in_list(my_list)
    print(f"Esta es la suma de los elementos de tu lista {sum_of_elements}")


main()