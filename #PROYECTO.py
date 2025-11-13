#PROYECTO FINAL
import random as rd
#//////////////////////1 Ingresas Productos//////////////////////
def definir_datos_productos():
    print("\n|Creacion de datos de los prpductos\n")
    productos = ("COMPUTADORA", "MOVIL", "ACCESORIOS")
    pro_descripcion = {}
    pro_beneficios = {}
    pro_precios = {}
    pro_codigos = {}
    #Cargar nombre en datos
    archivo2 = open("datos.txt", "w")
    for z in productos:
        archivo2.write(f"{z}")
        if z != productos[-1]:
            archivo2.write(",")
    archivo2.close()    
    # Definir descripcion
    i = 0
    print("|Ingresas descripciones:  ")
    while len(pro_descripcion) < 3:
        producto = productos[i]
        descripcion_producto = input(f"+ Agregar descripcion de {producto}: ")
        pro_descripcion[producto] = descripcion_producto
        i += 1
    i = 0
    #Cargar descripcion a txt
    archivo2 = open("datos.txt", "a")
    archivo2.write("\n")
    for z in productos:
        archivo2.write(f"{pro_descripcion[z]}")
        if z != productos[-1]: 
            archivo2.write(",")
    archivo2.close()
    # Definir beneficio tributario
    while len(pro_beneficios) < 3:
        beneficio_producto = rd.randint(1, 2)
        producto = productos[i]
        if beneficio_producto == 1:
            pro_beneficios[producto] = "Este producto tiene beneficio tributario (+18%)"
        else:
            pro_beneficios[producto] = "Este producto no tiene beneficio tributario"
        i += 1
    #Cargar beneficio tributario a txt
    archivo2 = open("datos.txt", "a")
    archivo2.write("\n")
    for z in productos:
        archivo2.write(f"{pro_beneficios[z]}")
        if z != productos[-1]:
            archivo2.write(",")
    archivo2.close()
    # Definir precio
    for producto in productos:
        if producto == "COMPUTADORA":
            precio_producto = rd.randint(500, 1500)
            while precio_producto % 2 != 0:
                precio_producto = rd.randint(500, 1500)
        elif producto == "MOVIL":
            precio_producto = rd.randint(300, 800)
            while precio_producto % 3 != 0:
                precio_producto = rd.randint(300, 800)
        else:         # "ACCESORIOS"
            precio_producto = rd.randint(50, 300)
            while precio_producto % 2 == 0:
                precio_producto = rd.randint(50, 300)
        pro_precios[producto] = precio_producto
    #Cargar precio a txt
    archivo2 = open("datos.txt", "a")
    archivo2.write("\n")
    for z in productos:
        archivo2.write(f"{pro_precios[z]}")
        if z != productos[-1]: 
            archivo2.write(",")
    archivo2.close()
    #Definir codigos
    i = 0
    while len(pro_codigos) < 3:
        codigo_producto = rd.randint(30000, 80000)
        if codigo_producto % 5 == 0:
            producto = productos[i]
            pro_codigos[producto] = codigo_producto
            i += 1  
    #Guardar códigos en el archivo
    archivo2 = open("datos.txt", "a")
    archivo2.write("\n")
    for z in productos:
        archivo2.write(f"{pro_codigos[z]}")
        if z != productos[-1]: 
            archivo2.write(",")
    archivo2.close()
    print("\n|Datos creados y guardados correctamente...")
#//////////////////////2 Registrar Ventas//////////////////////
def Registrar_ventas():
    #Actualiza el numero de venta
    try:
        file = open("n_venta.txt", "r")
        num_venta = int(file.read()) 
        file.close()
    except FileNotFoundError:
        num_venta = 100
    #imprimir numero de venta
    print(f"\nVenta N° {num_venta}\n")
    file = open("n_venta.txt", "w")
    num_venta += 1
    file.write(str(num_venta))
    file.close()
    #Obtener datos de productosd
    datos = []
    archivo3 = open("datos.txt", "r")
    for linea in archivo3:
        datos.append(linea.strip().split(","))
    archivo3.close()
    #Empezar venta
    print("|Estos son los productos disponibles:")
    for i in datos[0]:
        print(f"- {i}")
    compra = input("\n+ Ingrese el producto que desee adquirir: ").upper()
    while compra not in datos[0]:
        compra = input("#El producto ingresado no existe, vuelve a intentarlo: ").upper()
    print(f"|Producto seleccionado: {compra}")
    print(f"|Codigo:                {datos[4][datos[0].index(compra)]}")
    print(f"|Descripcion:           {datos[1][datos[0].index(compra)]}")
    print(f"|IGV:                   {datos[2][datos[0].index(compra)]}")
    igv = datos[2][datos[0].index(compra)]
    precio = float(datos[3][datos[0].index(compra)])
    if igv == "Este producto tiene beneficio tributario (+18%)":
        igv = "si"
        precio_igv = precio * 1.18
        print(f"|El precio más IGV es:  {precio_igv:.2f}")
    else:
        precio_igv = precio
        igv = "no"
        print(f"|El precio es:          {precio_igv:.2f}")
    #Verificar cantidad de productos dentro del limite
    while True:
        try:
            cantidad_productos = int(input("+ ¿Cuántas unidades desea comprar (máximo 10)?: "))
            if 1 <= cantidad_productos <= 10:
                break
            print("#La cantidad debe estar entre 1 y 10.")
        except ValueError:
            print("#Entrada inválida. Por favor, ingrese un número entero.")
    total = cantidad_productos * precio_igv
    print(f"\n|El total de su compra será: {total:.2f}")
    #Confirmar venta 
    while True:
        confirmar = input("+ ¿Confirmar compra? (Y/N): ").upper()
        if confirmar == "Y":
            print("\n|Se ha registrado la compra con exito...")
            archivo1 = open("Ventas.txt", "a")
            if archivo1.tell() != 0:
                archivo1.write("\n")
            archivo1.write(f"{num_venta},{compra},{cantidad_productos},{igv},{total:.2f}")
            archivo1.close()
            break
        elif confirmar == "N":
            print("\n|Compra cancelada...")
            file = open("n_venta.txt", "w")
            file.write(str(num_venta - 1))
            file.close()
            break
        else:
            print("#Ingrese una opcion valida, Y o N: ")        
#//////////////////////3 Modificar venta//////////////////////
def Modificar_venta():
    #Obtener datos
    ventas = []
    archivo5 = open("Ventas.txt", "r")
    for linea in archivo5:
        ventas.append(linea.strip().split(","))
    archivo5.close()
    #Mostrar venta
    while True:
        try:
            num_venta = int(input("\n+ Ingrese el número de la venta a modificar: "))
            break
        except ValueError:
            print("# Entrada inválida. Por favor, ingrese un número válido.")
    venta_encontrada = next((venta for venta in ventas if int(venta[0]) == num_venta), None)
    if not venta_encontrada:
        print(f"# La venta con número {num_venta} no existe.")
        return
    print("\n|Venta encontrada:\n")
    print(f"|Producto:             {venta_encontrada[1]}")
    print(f"|Cantidad actual:      {venta_encontrada[2]}")
    print(f"|Beneficio tributario: {venta_encontrada[3]}")
    print(f"|Total actual:         {venta_encontrada[4]}")
    #Modificar venta
    while True:
        try:
            nueva_cantidad = int(input("+ Ingrese la nueva cantidad (1-10): "))
            if 1 <= nueva_cantidad <= 10:
                break
            print("# La cantidad debe estar entre 1 y 10.")
        except ValueError:
            print("# Entrada inválida. Por favor, ingrese un número entero.")
    precio_unitario = float(venta_encontrada[4]) / int(venta_encontrada[2])
    nuevo_total = nueva_cantidad * precio_unitario
    venta_encontrada[2] = str(nueva_cantidad)
    venta_encontrada[4] = f"{nuevo_total:.2f}"
    #Guardar nueva venta
    archivo = open("Ventas.txt", "w")
    for venta in ventas:
        for campo in venta:
            archivo.write(campo)
            if campo != venta[-1]:
                archivo.write(",")
        archivo.write("\n")
    archivo.close()
    print("\n|La venta ha sido actualizada correctamente...\n")
#//////////////////////4 Ordenar ventas//////////////////////
def Ordenar_venta():
    #Obtener datos de venta
    ventas = []
    archivo5 = open("Ventas.txt", "r")
    for linea in archivo5:
        venta = linea.strip().split(",")
        ventas.append(venta)
    archivo5.close()
    #Algoritmo burbuja
    for i in range(len(ventas)):
        for j in range(len(ventas) - i - 1):
            if float(ventas[j][4]) > float(ventas[j + 1][4]):
                temp = ventas[j]
                ventas[j] = ventas[j + 1]
                ventas[j + 1] = temp
    #Reescribir informacion ordenada
    archivo5 = open("Ventas.txt", "w")
    for i in range(len(ventas)):
        if archivo5.tell() != 0:
            archivo5.write("\n")
        archivo5.write(f"{ventas[i][0]},{ventas[i][1]},{ventas[i][2]},{ventas[i][3]},{ventas[i][4]}")
    archivo5.close()
    print("\n|Se han ordenado las ventas correctamente...\n")
#//////////////////////5 Buscar venta//////////////////////
def buscar_venta():
    #Ordenar por quisksort
    def quicksort(lista):
        if len(lista) <= 1:
            return lista
        else:
            pivote = lista[0]
            menores = []
            mayores = []
            for i in lista[1:]:
                if int(i[0]) <= int(pivote[0]):
                    menores.append(i)
                else:
                    mayores.append(i)
            return quicksort(menores) + [pivote] + quicksort(mayores)
    #Obetener datos de ventas
    ventas = []
    archivo4 = open("Ventas.txt", "r")
    for linea in archivo4:
        if linea.strip():  # Solo agrega la línea si no está vacía
            ventas.append(linea.strip().split(","))
    archivo4.close()
    #Buscar venta para buscar
    while True:
        try:
            ven_buscar = int(input("\n+ Ingresar el N° de venta a buscar: "))
            if ven_buscar >= 100:
                break
            print("# El número de venta debe ser mayor o igual a 100.")
        except ValueError:
            print("# Entrada inválida. Por favor, ingrese un número válido.")
    #Busqueda binaria
    ventas_ordenadas = quicksort(ventas)
    izquierda, derecha = 0, len(ventas_ordenadas) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if int(ventas_ordenadas[medio][0]) == ven_buscar:
            venta = ventas_ordenadas[medio]
            print(f"\n| Datos de la venta N° {venta[0]}\n")
            print(f"|Producto:             {venta[1]}")
            print(f"|Cantidad:             {venta[2]}")
            print(f"|Beneficio tributario: {venta[3]}")
            print(f"|Valor de venta:       {venta[4]}")
            return
        elif int(ventas_ordenadas[medio][0]) < ven_buscar:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    #Si no existe la venta
    print(f"# La venta N° {ven_buscar} no existe.")
 #//////////////////////6 Venta mas alta//////////////////////
def venta_alta():
    #Leer Ventas y obtener informacion
    ventas = []
    archivo4 = open("Ventas.txt", "r")
    for linea in archivo4:
        ventas.append(linea.strip().split(","))
    archivo4.close()
    #buscar valor mas alto
    ven_alta = 0.0
    n_venta_a = []
    for i in range(len(ventas)):
        temp = float(ventas[i][4])
        if temp > ven_alta:
            ven_alta = temp
            n_venta_a = ventas[i]
    print("\n| La venta con mayor valor fue:\n")
    print(f"|La N° {n_venta_a[0]}")
    print(f"|Producto:             {n_venta_a[1]}")
    print(f"|Cantidad:             {n_venta_a[2]}")
    print(f"|Beneficio tributario: {n_venta_a[3]}")
    print(f"|Valor total:          {ven_alta}")
 #//////////////////////MENU PRINCIPAL//////////////////////
def menu_principal():
    while True:
        print("\n---- Sistema de Gestión de Ventas ----")
        print("[1] Definir datos de productos")
        print("[2] Registrar una venta")
        print("[3] Buscar una venta")
        print("[4] Modificar una venta")
        print("[5] Ordenar ventas")
        print("[6] Calcular venta mas alta")
        print("[7] Salir")

        opcion = input("\n+ Seleccione una opción [1-7]: ")

        if opcion == "1":
            definir_datos_productos()
        elif opcion == "2":
            Registrar_ventas()
        elif opcion == "3":
            buscar_venta()
        elif opcion == "4":
            Modificar_venta()
        elif opcion == "5":
            Ordenar_venta()
        elif opcion == "6":
            venta_alta()
        elif opcion == "7":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Por favor, ingrese un valor del 1 al 7.")
menu_principal()