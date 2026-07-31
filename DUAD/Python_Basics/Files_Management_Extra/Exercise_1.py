def convert_file(path):
    file_string = ""
    with open(path, 'r', encoding='utf-8') as file:
        lines = file.readlines()
        for index in range(len(lines)):
            lines[index]= lines[index].rstrip()
            file_string = file_string + lines[index] + " "
    return file_string


def write_file(path, lines):
    with open(path, 'x', encoding='utf-8') as file:
        string_file = file.write(lines)
    return string_file


def main():
    try:
        path_1 = input("Ingresa la ruta del archivo: ") 
        path_2 = input("Ingresa la ruta de destino del arichvo a crear: ")
        name_of_file = input("Ingresa el nombre del archivo a crear: ")
        path_2 = path_2 + "\\" + name_of_file + ".txt"
        file_as_string = convert_file(path_1)
        write_file(path_2, file_as_string)
        print("EL ARCHIVO FUE CREADO CORRECTAMENTE!. Este es el archivo convertido a string: ", file_as_string)

    except Exception as ex:
        print(f"ERROR!!!. Detalles: {ex}" )

main()
    
