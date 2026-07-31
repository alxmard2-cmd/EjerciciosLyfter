my_list = []

number_of_elements = int(input("Cuantos elementos ingresaras en la lista? "))

for number in range(0 , number_of_elements):
    element = int(input(f"Ingresa el elemento {number + 1}: "))
    my_list.append(element)

minimum = my_list[0]

for index in my_list:
    if index < minimum:
        minimum = index

print(f"El menor valor es {minimum}")

