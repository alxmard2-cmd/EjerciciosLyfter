def open_file(path):
    with open(path, 'r', encoding = 'utf-8') as file:
        words = file.read()
    return words

def counting_words(words):
    counter = 0
    for letter in words:
        if letter == " " or letter == "\n":
            counter += 1
    return counter+1

def main():
    try:
        file_path = r"C:\Users\alxma\OneDrive\Documentos\Lyfter\Python\Ejercicios_extra_manejo_archivos\New_text.txt"
        words_in_file = open_file(file_path)
        number_of_words = counting_words(words_in_file)
        print(f"Este archivo contiene {number_of_words} palabras")

    except Exception as ex:
        print(f"Error. Detalles: {ex}")

main()

