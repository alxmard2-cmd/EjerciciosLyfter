my_list = []
new_list = []

for number in range (0 , 5):
    element = input(f"Ingresa la palabra {number+1}: ")
    my_list.append(element)

for index in my_list:
    if len(index) > 4:
        new_list.append(index)

print(f"Tu lista original es: {my_list}")
print(f"Tu nueva lista es: {new_list}")

