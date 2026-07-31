
my_hotel = {}
room = {}
rooms = []

my_hotel['name']= input("Ingresa el nombre del hotel: ")
my_hotel['number_of_stars'] = int(input("Numero de estrellas del hotel: "))

number_of_rooms = int(input("Cuantas habitaciones registrara? "))

for index in range(0,number_of_rooms):

    room = { 'number' : int(input("Ingresa el numero de cuarto: ")),
            'floor' : int(input("Ingresa el piso: ")),
            'price_per_night' : float(input("Ingresa el precio por noche: "))
    } 
    rooms.append(room)

my_hotel['rooms'] = rooms 

print(my_hotel)