import json

def read_json_file(json_file):
    with open(json_file) as file:
        dict_data = json.load(file)
    return dict_data

def add_pokemon(pokemon_list):
    try:
        new_pokemon = {}
        skills_list = []
        dict_stats = {}
        print("\nINGRESA LOS DATOS DEL NUEVO POKEMON...\n")
        new_pokemon["name"] = input("Ingresa el nombre del pokemon: ")
        new_pokemon["type"] = input("Ingresa el tipo de pokemon: ")
        new_pokemon["level"] = int(input("Ingresa el nivel del pokemon: "))
        new_pokemon["weight_kg"] = float(input("Ingresa el peso del pokemon: "))

        shiny_or_not = input("El pokemon es brillante? (si o no): ")
        if shiny_or_not == 'si':
            shiny_or_not = True
        elif shiny_or_not == 'no': 
            shiny_or_not = False
        else:
            raise ValueError
        
        new_pokemon["is_shiny"] = shiny_or_not

        held_item = input("Tiene algun item equipado?(si o no): ")
        if held_item == 'si':
            held_item = input("Ingresa el nombre del item: ")
        elif held_item == 'no':
            held_item = None
        else:
            raise ValueError
        new_pokemon["held_item"] = held_item

        number_of_skills = int(input("Cuantas skills tiene el pokemon? "))

        for index in range(0, number_of_skills):
            skill = input(f"Ingresa la habilidad {index+1}: ")
            skills_list.append(skill)
        
        new_pokemon["skills"] = skills_list

        print("\nSTATS ")
        dict_stats["hp"] = int(input("\nIngresa los Health Points: "))
        dict_stats["attack"] = int(input("Ingresa los puntos de ataque: "))
        dict_stats["defense"] = int(input("Ingresa los puntos de defensa: "))
        dict_stats["sp_attack"] = int(input("Ingresa los puntos de ataque especial: "))
        dict_stats["sp_defense"] = int(input("Ingresa los puntos de defensa especial: "))
        dict_stats["speed"] = int(input("Ingresa los puntos de velocidad: "))
        
        new_pokemon["stats"] = dict_stats
        pokemon_list.append(new_pokemon)
        return pokemon_list    
    except ValueError as error:
        print("Error. Detalles: ", error)

def save_file(json_route, updated_data):
    with open(json_route, 'w', encoding='utf-8') as file:
        json.dump(updated_data, file, indent=4)
        print("ARCHIVO GUARDADO CON EXITO!")

def main():
    try:
        json_file_route = input("Ingresa la ruta del archivo JSON a leer: ")
        json_data = read_json_file(json_file_route)
        updated_pokemon = add_pokemon(json_data)
        json_new_route = input("\nIngresa la nueva ruta de destino del archivo JSON: ")
        json_new_name =  input("\nIngresa el nombre del archivo nuevo: ")
        json_new_route = json_new_route + "\\" + json_new_name + ".json"
        save_file(json_new_route, updated_pokemon)

    except Exception as error:
        print(f"Error. Detalles: ", error)
        #error

main()