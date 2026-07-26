print("BIENVENIDO AL COMPARADOR DE NUMEROS")

first_number = int(input("ingresa el primer número: "))
second_number = int(input("ingresa el segundo número: "))
third_number = int(input("Ingresa el tercer número: "))

if first_number > second_number and first_number > third_number:
    print(f"El numero mayor es el primero: {first_number}")

elif second_number > first_number and second_number > third_number:
    print(f"El numero mayor es el segundo: {second_number}")

elif third_number > first_number and third_number > second_number:
    print(f"El numero mayor es el tercero: {third_number}")

elif first_number == second_number and second_number == third_number:
    print("Los tres numeros son iguales!")


