import csv

def write_csv_file(file_path, data):
    with open(file_path, 'w', encoding='utf-8', newline='') as file:
        headers = data[0].keys()
        writer = csv.DictWriter(file, fieldnames=headers, delimiter="\t")
        writer.writeheader()
        writer.writerows(data)
        print("ARCHIVO GUARDADO CORRECTAMENTE!")

def main():
    try:
        videogames_list = []
        number_of_games = int(input("Cuantos videojuegos ingresaras? "))
        for number in range(0,number_of_games):
            videogame = {}
            videogame['Nombre'] = input(f"\nIngresa el nombre del juego {number+1}: ")
            videogame['Género'] = input(f"Ingresa el Género del juego {number+1}: ")
            videogame['Desarrollador'] = input(f"Ingresa el desarrollador del juego {number+1}: ")
            videogame['Clasificación ESRB'] = input(f"Ingresa la clasificación ESRB del juego {number+1}: ")
            videogames_list.append(videogame)

        print("\nEsta es tu lista de videojuegos: ", videogames_list)

        path_1 = input("\nIngresa la ruta donde quieres guardar el archivo csv: ")
        file_name = input("Ingresa el Nombre del archivo: ")
        path_1 = path_1 + "\\" + file_name + ".csv"
        write_csv_file(path_1, videogames_list)

    except Exception as error:
        print(f"ERROR!. Detalles: {error}")

main()