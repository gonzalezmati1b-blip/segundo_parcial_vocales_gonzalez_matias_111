from funciones_main import *
import os


def main ():

    #leer el archivo
    lectura = leer_archivo("texto.txt")
    x = len(lectura)

    estadisticas = {
        "A": 0,
        "E": 0,
        "I": 0,
        "O": 0,
        "U": 0
        }

    i = 0

    while i < x:

        #Crear matriz
        matriz = crear_matriz(lectura[i])

        #Mostrar matriz
        print(f"Matriz de la linea {i+1} del archivo")
        mostrar_matriz(matriz)
        
        print("==============================")

        #Mostrar matriz de vocales
        print(f"Matriz de las vocales de la linea {i+1} del archivo")
        matriz_vocales = generar_matriz_vocales(matriz)
        mostrar_matriz(matriz_vocales)

        #Actualizar las estadisticas
        actualizar_estadisticas(matriz_vocales, estadisticas)

        i += 1
        os.system("pause")
        os.system("cls")
    
    #Mostrar estadisticas
    vocales = calcular_vocales(estadisticas)
    print("---ESTADISTICAS---")
    print(f"Matrices procesadas: {x}")
    print(f"Vocales encontradas: {vocales}")
    mostrar_diccionario(estadisticas)
    os.system("pause")
    os.system("cls")

if __name__ == "__main__":
    main()