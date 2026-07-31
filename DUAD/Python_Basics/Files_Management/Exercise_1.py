def read_songs_file(path):
    with open(path, 'r', encoding='utf-8') as file:
        lines = file.readlines()
    return lines

def order_songs(lines):
    lines.sort()
    return lines
    

def write_songs_list(path, lines):
    with open(path, 'x', encoding='utf-8') as file:
        file.writelines(lines)


def main():
    try:
        route_1 = input("Ingresa la ruta donde esta localizado el archivo de canciones: ")
        route_2 = input("Ingresa la ruta donde quieres guardar el archivo con las canciones ordenadas: ")
        name_of_file = input("Ingresa el nombre del archivo: ")
        route_2 = route_2+ '\\' + name_of_file + ".txt"
        read_songs = read_songs_file(route_1)
        songs_in_order = order_songs(read_songs)
        print("Lista ordenada:\n")
        for song in songs_in_order:
            print(song)        
        write_songs_list(route_2, songs_in_order)

        print("TU ARCHIVO HA SIDO CREADO CORRECTAMENTE")
    except Exception as error:
        print(f"ERROR! Detalles: {error}")

main()