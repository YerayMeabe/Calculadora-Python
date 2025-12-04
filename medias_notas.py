# Medias de notas
import os

# Limpiamos pantalla
def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

limpiar_pantalla()
print("--- MI PRIMER PROYECTO EN GITHUB ---")
print("Calculadora de media universitaria")

nombre = input("¿Cuál es tu nombre? ")
asignatura = input("¿Qué asignatura estás cursando? ")

# Pedir al usuario
try:
    nota1 = float(input("Nota del parcial 1: "))
    nota2 = float(input("Nota del parcial 2: "))

    media = (nota1 + nota2) / 2

    print(f"\nResultados para {nombre}:")
    print(f"En la asignatura {asignatura}, tu media es: {media}")

    if media >= 5:
        print("Has aprobado")
    else:
        print("Has suspendido")

except ValueError:
    print("¡Error! Tienes que introducir números, no letras.")
