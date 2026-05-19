import time
import csv
import sqlite3
from openpyxl import Workbook, load_workbook

datos = []

# Funciones de Carga 
def cargar_txt(ruta, tiene_cabecera):
    registros = []
    with open(ruta, "r", encoding="utf-8") as archivo:
        if tiene_cabecera:
            archivo.readline()  # Saltar primera linea
        for linea in archivo:
            linea = linea.strip()
            if linea == "":
                continue
            partes = linea.split(",")
            if len(partes) == 4:
                registros.append(partes)
    return registros

def cargar_csv(ruta, cabecera):
    registros = []
    with open(ruta, "r", encoding="utf-8") as archivo:
        lector = csv.reader(archivo)
        if cabecera:
            next(lector)  
        for fila in lector:
            if len(fila) == 4:
                registros.append(fila)
    return registros

def cargar_excel(ruta, cabecera):
    registros = []
    libro = load_workbook(ruta)
    hoja = libro.active
    filas = list(hoja.rows)
    inicio = 1 if cabecera else 0
    for i in range(inicio, len(filas)):
        fila = filas[i]
        if len(fila) >= 4:
            # Usamos las primeras 4 celdas y las convertimos a texto para evitar errores por datos
            id_val = str(fila[0].value) if fila[0].value is not None else ""
            nombre = str(fila[1].value) if fila[1].value is not None else ""
            edad = str(fila[2].value) if fila[2].value is not None else ""
            puntaje = str(fila[3].value) if fila[3].value is not None else ""
            registros.append([id_val, nombre, edad, puntaje])
    return registros

def cargar_db(ruta, tabla):
    registros = []
    conexion = sqlite3.connect(ruta)
    cursor = conexion.cursor()
    # Especificamos columnas para que el orden sea fijo
    cursor.execute(f"SELECT id_persona, nombre, edad, puntaje_evaluacion FROM {tabla}")
    for fila in cursor.fetchall(): # Ciclo para procesar cada fila 
        if len(fila) >= 4:
            registros.append([str(fila[0]), str(fila[1]), str(fila[2]), str(fila[3])])
    conexion.close()
    return registros

def cargar_datos():
    global datos
    datos = []
    
    print("\n-- Tipo de archivo -- ")
    print("1 - Archivo .TXT")
    print("2 - Archivo .CSV")
    print("3 - Archivo Excel (.xlsx)")
    print("4 - Base de datos SQLite (.db)")
    opcion = input("Seleccione: ")
    ruta = input("Ruta completa del archivo/base de datos: ")
    
    try:  # Validadores para evitar errores por estructuras distintas
        if opcion == "1":
            cab = input("¿La primera línea es cabecera? (s/n): ").lower() == 's'
            datos = cargar_txt(ruta, cab)
        elif opcion == "2":
            cab = input("¿La primera fila es cabecera? (s/n): ").lower() == 's'
            datos = cargar_csv(ruta, cab)
        elif opcion == "3":
            cab = input("¿La primera fila es cabecera? (s/n): ").lower() == 's'
            datos = cargar_excel(ruta, cab)
        elif opcion == "4":
            tabla = input("Nombre de la tabla: ") # Tabla a llamar 
            datos = cargar_db(ruta, tabla)
        else:
            print("Opción no válida")
            return
    except Exception as e:
        print(f"Error al cargar: {e}")
        return
    
    print("Se cargaron los", len(datos), " registros correctamente")

# Algoritmos

def bubble_sort(lista, contador):
    n = len(lista)
    intercambiado = True
    inicio = 0
    fin = n - 1

    while intercambiado:
        intercambiado = False

        #  Pasada izquierda a derecha
        for i in range(inicio, fin):
            contador[0] += 1
            if int(lista[i][3]) > int(lista[i + 1][3]):
                lista[i], lista[i + 1] = lista[i + 1], lista[i]
                intercambiado = True

        # Si no hubo intercambios, ya está ordenado
        if not intercambiado:
            print("Optimización: parada temprana (array ya ordenado)")
            break

        # Reducimos el límite derecho
        intercambiado = False
        fin -= 1

        # 2. Pasada derecha → izquierda
        for i in range(fin - 1, inicio - 1, -1):
            contador[0] += 1
            if int(lista[i][3]) > int(lista[i + 1][3]):
                lista[i], lista[i + 1] = lista[i + 1], lista[i]
                intercambiado = True

        # Aumentamos el límite izquierdo
        inicio += 1

# Implementación de Shell Sort como versión optimizada de Insertion Sort
def insertion_sort(lista, contador): 
    n = len(lista)                  

    # inicializamos el gap (separación)
    gap = n // 2

    # vamos reduciendo el gap
    while gap > 0:

        # Insertion Sort modificado con reducción de brecha (Shell Sort)
        for i in range(gap, n):
            clave = lista[i]
            valor_clave = int(clave[3])

            j = i

            # desplazamos elementos separados por brecha
            while j >= gap and int(lista[j - gap][3]) > valor_clave:
                contador[0] += 1
                lista[j] = lista[j - gap]
                j -= gap

            lista[j] = clave

        # reducimos brecha
        gap //= 2

def selection_sort(lista, contador):
    n = len(lista)

    for i in range(n):

        indice_minimo = i

        # Encontramos el mínimo mediante comparacion de puntaje
        for j in range(i + 1, n):
            contador[0] += 1
            if int(lista[j][3]) < int(lista[indice_minimo][3]):
                indice_minimo = j

        # Guardamos el valor mínimo
        valor_minimo = lista[indice_minimo]

        # Desplazamos elementos a la derecha 
        while indice_minimo > i:
            contador[0] += 1
            lista[indice_minimo] = lista[indice_minimo - 1]
            indice_minimo -= 1

        # Colocamos el mínimo en su posición correcta
        lista[i] = valor_minimo

# Función que muestra la complejidad dependiendo de la seleccionada
def complejidad(tipo):
    if tipo == "bubble":
        return "Big O: O(n²) | Big Θ: Θ(n²) | Big Ω: Ω(n)"

    elif tipo == "insertion":
        return "Big O: O(n²) | Big Θ: Θ(n²) | Big Ω: Ω(n)"

    elif tipo == "selection":
        return "Big O: O(n²) | Big Θ: Θ(n²) | Big Ω: Ω(n²)"

# Metricas de el tiempo mas iteraciones
def medir(algoritmo, tipo):
    copia = datos[:]
    contador = [0]

    inicio = time.time()
    algoritmo(copia, contador)
    fin = time.time()

    tiempo = round((fin - inicio) * 1000, 2) # La multiplicación al final es para convertirlo a ms

    comp = complejidad(tipo)

    print("\nResultados:")
    print("Tiempo:", tiempo, "ms")
    print("Iteraciones:", contador[0])
    print(comp)

    return copia, tiempo, contador[0], comp

# Libreria de Excel
def exportar(lista, nombre, tiempo=None, iteraciones=None, complejidad=None):
    wb = Workbook()
    ws = wb.active

    ws.append(["id", "nombre", "edad", "puntaje"])

    for fila in lista:
        ws.append([
            int(fila[0]),
            fila[1],
            int(fila[2]),
            int(fila[3])
        ])

    #  Solo si existen, se agregan
    if tiempo is not None:
        ws.append([])
        ws.append(["Resumen"])
        ws.append(["Tiempo (ms)", tiempo])
        ws.append(["Iteraciones", iteraciones])
        ws.append(["Complejidad", complejidad]) # Aparecen al final del Excel

    wb.save(nombre + ".xlsx")

# Banderas
while True:
    print("\n***************** Menu ******************")
    print("Escoja una de las opciones: ")
    print("1 - Cargar datos")
    print("2 - Bubble Sort")
    print("3 - Insertion Sort")
    print("4 - Selection Sort")
    print("5 - Salir del programa")
    print("Recordar NO usar comillas al poner la ruta del archivo")
    print("****************************************")

    op = input("Opcion: ") # Opciones 

    if op == "1":
        cargar_datos()

    elif op == "2":
        if not datos:
            print("Primero debe cargar datos (opción 1).")
        else:
            print("Bubble Sort")
            resultado, tiempo, iteraciones, comp = medir(bubble_sort, "bubble")
            exportar(resultado, "bubble", tiempo, iteraciones, comp)

    elif op == "3":
        if not datos:
            print("Primero debe cargar datos (opción 1).")
        else:
            print("Insertion Sort")
            resultado, tiempo, iteraciones, comp = medir(insertion_sort, "insertion")
            exportar(resultado, "insertion", tiempo, iteraciones, comp)

    elif op == "4":
        if not datos:
            print("Primero debe cargar datos (opción 1).")
        else:
            print("Selection Sort")
            resultado, tiempo, iteraciones, comp = medir(selection_sort, "selection")
            exportar(resultado, "selection", tiempo, iteraciones, comp)

    elif op == "5":
        print("Hasta luego")
        break 