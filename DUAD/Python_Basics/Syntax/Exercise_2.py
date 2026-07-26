name = input("Escribe tu nombre: ")
last_name = input("Escribe tu apellido: ")
age = int(input("Escribe tu edad: "))

if age < 2 : 
    print(f"{name + " " + last_name} eres un bebé")

elif age < 11:
    print(f"{name + " " + last_name} eres un niño")

elif age < 14:
    print(f"{name + " " + last_name} eres un preadolescente")

elif age < 18:
    print(f"{name + " " + last_name} eres un adolescente")

elif age < 26:
    print(f"{name + " " + last_name} eres un adulto joven")

elif age < 60:
    print(f"{name + " " + last_name} eres un adulto")

elif age >= 60:
    print(f"{name + " " + last_name} eAres un adulto mayor")
