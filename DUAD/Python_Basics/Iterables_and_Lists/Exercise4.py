numbers_list = []
index = 0


for index in range (0 , 10):
    element = int(input(f"Ingresa el elemento {index+1}: "))
    numbers_list.append(element)

highest = numbers_list[0]

for number in numbers_list:
    if number > highest:
        highest = number

print(f"Los numeros ingresados fueron: {numbers_list}. El mas alto fue {highest}")
