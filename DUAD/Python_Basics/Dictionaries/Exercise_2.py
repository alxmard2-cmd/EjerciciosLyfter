my_list_a = []
my_list_b = []
my_dictionary = {}

number_counter = int(input("Cuantos datos ingresaras en cada lista? "))

for index in range(0 , number_counter):
    element = input(f"Ingresa la key {index + 1}: ")
    my_list_a.append(element)
    second_element = input(f"Ingresa el value {index+1}: ")
    my_list_b.append(second_element)
    my_dictionary[element] = second_element

print(f"Esta es la lista A: {my_list_a}")
print(f"Esta es la lista B: {my_list_b}")
print(f"Este es el diccionario de las dos listas: {my_dictionary}")