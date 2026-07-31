print("BIENVENIDO AL CALCULADOR DE NOTAS ESTUDIANTILES")
total_grades = int(input("Ingresa el numero de notas a calcular: "))
grades_counter = 1
current_grade = 0
approved_grades = 0
failed_grades = 0
average_approved_grades = 0
average_failed_grades = 0
total_average = 0


while (grades_counter <= total_grades):
    current_grade = int(input(f"Ingresa la nota {grades_counter}: "))
    if current_grade < 70:
        failed_grades = failed_grades + 1
        average_failed_grades = average_failed_grades + current_grade
        grades_counter += 1
    else :
        approved_grades = approved_grades + 1
        average_approved_grades = average_approved_grades + current_grade
        grades_counter += 1
    
total_average = (average_approved_grades + average_failed_grades)/total_grades   

if failed_grades == 0:
    print("El estudiante no tuvo notas desaprobadas")
else:
    average_failed_grades = average_failed_grades / failed_grades

if approved_grades == 0:
    print("El estudiante no tuvo notas aprobadas")
else:
    average_approved_grades = average_approved_grades / approved_grades


print(f"El estudiante tiene esta cantidad de notas aprobadas: {approved_grades}")
print(f"Este es el promedio de notas aprobadas: {average_approved_grades}")

print(f"El estudiante tiene esta cantidad de notas desaprobadas {failed_grades}")
print(f"Este es el promedio de notas desaprobadas: {average_failed_grades}")

print(f"Este es el promedio total de notas: {total_average}")

