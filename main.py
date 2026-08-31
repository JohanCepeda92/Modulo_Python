#Programa para inscripcion de cursos, validar edades de los participantes, hacer calculos de costos
#Y si la persona va a tener descuentos

#El primero es la carpeta, el segundo el archivo
from Validaciones.Validaciones import validar_nombre,validar_edad,validar_horas
from Matematicas.Calculos import calcular_costo

print("==MATRICULA DEL CURSO==")

#VARIABLES

nombre=input("Ingresa tu nombre: ")
edad=int(input("Ingresa tu edad: "))
horas=int(input("Cuantas horas dura el curso: "))

#Validaciones
#Validar el nombre de la persona desde el archivo de validaciones.

if not validar_nombre(nombre):
    print("ERROR!! El nombre no puede estar vacío")
#Codigo para matricular a la persona, el nombre es valido
elif not validar_edad(edad):
    print("No puedes matricularte. O eres muy joven o ya eres una momia")
else:
    valor_hora=int(input("Introduce el valor por hora del curso: "))
    horas=int(input("Introduce la cantidad de horas del curso: "))
    costo=calcular_costo(horas,valor_hora)
    print(f"Bienvenido sujeto {nombre}")
    print(f"Costo del curso: {costo}")

#Intenten Validar las horas del curso
#Crear una funcion para hacer un descuento del 10% si la persona es mayor a 65 años:
