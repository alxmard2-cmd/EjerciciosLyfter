element_counter = int(input("Cuantos elementos ingresaras en tu lista? "))
my_list = []

for index in range(0,element_counter): 
    element = input(f"Ingresa el elemento {index + 1}: ")
    my_list.append(element)

print(f"Esta es tu lista {my_list}")

first_element = my_list[0]
my_list[0] = my_list[element_counter-1]
my_list[element_counter-1] = first_element

print(f"Esta es tu lista con el primer y ultimo elemento invertidos: {my_list}")