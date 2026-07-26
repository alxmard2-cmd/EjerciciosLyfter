my_list = []
negative_number = 0

number_of_elements = int(input("Cuantos elementos ingresaras en la lista? ")) 

for number in range(0 , number_of_elements):
    element = int(input(f"Ingresa el elemento {number + 1}: "))
    my_list.append(element)
    if element <= 0:
        negative_number += 1

if negative_number > 0:
    print("Hay al menos un número negativo o 0")
else:
    print("Todos los numeros son positivos")
    