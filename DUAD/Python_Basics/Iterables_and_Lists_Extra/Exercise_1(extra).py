my_list = []
number_counter = int(input("Cuantos numeros ingresaras en la lista: "))
number_to_search = int(input("Cual numero quieres buscar: "))
number_found = 0

for number in range(0 , number_counter):
    element = int(input(f"Ingresa el elemento {number+1}: "))
    if element == number_to_search:
        number_found += 1
    my_list.append(element)
    
if number_found == 1:
    print(f"El numero {number_to_search} aparece {number_found} vez")
else:
    print(f"El numero {number_to_search} aparece {number_found} veces")
