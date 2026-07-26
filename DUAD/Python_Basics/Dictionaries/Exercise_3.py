list_of_keys = []
employee = {}
index = 0
number = 0

number_of_items = int(input("Numero de Items a ingresar: "))

for index in range(number_of_items):
    key_employee = input(f"Ingresa la key {index+1}: ")
    employee[key_employee] = input(f"Ingresa el value {index+1}: ")

print(f"Diccionario original: {employee}")

keys_to_delete = int(input("Ingresa el numero de keys a eliminar: "))

for number in range(keys_to_delete):
    name_of_key = input(f"Ingresa el nombre de la key {number+1} a eliminar ")
    list_of_keys.append(name_of_key)

for key in list_of_keys:
    employee.pop(key)

print(f"Lista de elementos a eliminar: {list_of_keys}")

print(f"Diccionario final: {employee}")