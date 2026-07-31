print("ADIVINA UN NUMERO SECRETO DEL 1 AL 10")
user_number = int(input("Ingresa un numero: "))
import random
random_number = random.randint(1, 10)

while user_number != random_number: 
    user_number = int(input("Numero incorrecto, elige otro numero: "))

print (f"Adivinaste!, el numero es {random_number}")