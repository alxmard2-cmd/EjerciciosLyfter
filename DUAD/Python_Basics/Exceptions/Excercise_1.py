def sum_a_number(present_number):
    while True:
        try:
            number = float(input("\nIngresa el valor a sumar: "))
            sum_result = present_number + number
            return sum_result
        except ValueError as e:
            print(f"Error [ValueError], No se puede usar strings para sumar. Detalles: {e}\n\nIngresa un numero!\n")


def subtract_a_number(present_number):
    while True:
        try:
            number = float(input("\nIngresa el valor a restar: "))
            subtract_result = present_number - number
            return subtract_result
            
        except ValueError as e:
            print(f"Error [ValueError], No se puede usar strings para restar. Detalles: {e}\n\nIngresa un numero!\n")


def multiply_a_number(present_number):
    while True: 
        try:
            number = float(input("\nIngresa el valor a multiplicar: "))
            multiply_result = present_number * number
            return multiply_result
        except ValueError as e:
            print(f"Error [ValueError], No se puede usar strings para multiplicar. Detalles: {e}\n\nIngresa un numero!\n")
    


def divide_a_number(present_number):
    while True:
        try:
            number = float(input("\nIngresa el valor del divisor: "))
            division_result = present_number / number
            return division_result
        except ZeroDivisionError as e:
            print(f"Error [ZeroDivisionError], No se puede dividir un numero entre cero. Detalles: {e}\n\nIngresa un numero diferente a 0!\n") 
        except ValueError as e:
            print(f"Error [ValueError], No se puede usar strings para dividir. Detalles: {e}\n\nIngresa un numero!\n")


def main():
    current_number = 20
    while True:
        try:   
                user_selection = int(input(f"NUMERO ACTUAL = {current_number}\n\nIngresa una opcion del menu:\n 1.Suma\n 2.Resta\n 3.Multiplicacion\n 4.Division\n 5.Borrar resultado\n 6.Salir\n\n"))

                if user_selection<1 or user_selection>6:
                    raise ValueError("Numero Invalido!")
                
                elif user_selection == 1:
                    current_number = sum_a_number(current_number)
                    print(f"\nEl resultado es: ", current_number)
                    
                elif user_selection == 2:
                    current_number = subtract_a_number(current_number)
                    print(f"\nEl resultado es: ", current_number)
                    
                elif user_selection == 3:
                    current_number = multiply_a_number(current_number)
                    print(f"\nEl resultado es: ", current_number)

                elif user_selection == 4:
                    current_number = divide_a_number(current_number)
                    print(f"\nEl resultado es: ", current_number)

                elif user_selection == 5:
                    current_number = 0
                    
                elif user_selection == 6:
                    break
        
        except Exception as ex:
            print(f"\n\nERROR!. Ingresa un numero valido! (Entre 1 y 6). Detalles {ex}\n\n")
            
main()