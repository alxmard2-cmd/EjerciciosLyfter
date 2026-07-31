def check_for_prime_numbers(my_list):
    prime_numbers_list = []
    is_prime = True

    for counter in range(len(my_list)):
        element = my_list[counter]
        if element == 2:
            prime_numbers_list.append(element)

        elif element>2:             
            for index in range(2,(element-1)):
                if element%index==0:
                    is_prime = False
                    break
            if is_prime == True:
                prime_numbers_list.append(element)
            is_prime = True
        
    return prime_numbers_list


def main():

    my_list = []
    number_list = 0
    user_number = int(input("Cuantos numeros ingresaras en la lista? "))

    for number_list in range(user_number):
        my_element = int(input(f"Ingresa el elemento {number_list+1} "))
        my_list.append(my_element)
    
    print("Esta es tu lista: ", my_list)
    print("Esta es la lista de numeros primos dentro de tu lista: ", check_for_prime_numbers(my_list))


main()
        



    
