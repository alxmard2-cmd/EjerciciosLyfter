my_list = []
new_list = []
sum_numbers = 0

list_length = int(input("Cuantos elementos ingresaras en la lista? "))

for number in range(0 , list_length):
    element = int(input(f"Ingresa el elemento {number+1}: "))
    my_list.append(element)
    sum_numbers = sum_numbers + element 

average = sum_numbers / list_length

for index in my_list: 
    if index > average:
        new_list.append(index)

print(f"Promedio: {average}")
print(f"Nueva lista: {new_list}")


