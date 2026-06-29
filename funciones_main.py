def leer_archivo(ruta):
    with open(ruta, "r", encoding="UTF-8") as archivo:
        lectura = archivo.readlines()
    return lectura

def truncar_cadena(cadena: str, inicio: int = 0, final: int = 0) -> str:
    if final > 0 and cadena[len(cadena) - 1] != "\n":
        final = 0
    nueva_cadena = ""
    for i in range(inicio, len(cadena) - final):
        nueva_cadena += cadena[i]
    return nueva_cadena

def crear_matriz(linea):
    linea = truncar_cadena(linea, 0, 1)
    matriz = []
    for i in range(0, len(linea), 3):
        fila = []        
        for j in range(i, i + 3):
            fila.append(linea[j])
        matriz.append(fila)
    return matriz

def mostrar_matriz(matriz):
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            print(matriz[i][j], end = " ")
        print()

def generar_lista_vocales(matriz):
    lista_vocales = ["A", "E", "I", "O", "U"]
    vocales = []
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if buscar_letra_lista(lista_vocales, matriz[i][j]):
                vocales.append(matriz[i][j])   
    return vocales

def buscar_letra_lista(lista, letra_buscada):
    encontrado = False
    for i in range(len(lista)):
        if lista[i] == letra_buscada:
            encontrado = True
    return encontrado

def generar_matriz_vocales(matriz):
    vocales = generar_lista_vocales(matriz)
    while (len(vocales)) < 9:
        vocales.append("*")
    matriz = convertir_lista_matriz(vocales)
    return matriz

def convertir_lista_matriz(lista):
    matriz = []
    for i in range(0, len(lista), 3):
        fila = []       
        for j in range(i, i + 3):
            fila.append(lista[j])
        matriz.append(fila)
    return matriz

def actualizar_estadisticas(matriz, estadisticas):
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] != "*":
                estadisticas[matriz[i][j]] += 1

def mostrar_diccionario(diccionario):
    for clave in diccionario:
        print(f"La letra {clave} aparecio {diccionario[clave]} veces")

def calcular_vocales(diccionario):
    vocales = 0
    for clave in diccionario:
        vocales += diccionario[clave]
    return vocales