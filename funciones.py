import random

# SE CREA UNA FUNCION LLAMADA CARGAR JUEGOS, PASA COMO PARAMETRO LA RUTA Y DEVUELVE/RETORNA UNA LIST o None SI FALLA
def cargar_juegos(ruta: str) -> list | None:
    """
    Lee el archivo CSV de juegos, arma una lista de diccionarios (uno por videojuego),
    se ignora la primera linea y convierte los tipos de cada campo
    parametros:
    -ruta(str): es una ruta relativa del archivo CSV a leer.
    retorno:
    -list: lista de diccionario con los juegos (vacia si el archivo no tiene datos)
    -None: si el archivo no existe o tiene un formato invalido
    
    """
    resultado = None # VARIABLE CON None (NO TENEMOS NADA O ALGO PUEDE FALLAR)
    # Intenta ejecutar la lectura y conversión de datos; si algo falla, salta al bloque except
    try:
        # Abre el archivo en modo lectura ("r") con codificación UTF-8 y lo cierra automáticamente al salir del bloque
        with open(ruta,"r",encoding="utf-8") as archivo:
            # Lee todo el contenido del archivo como un único string
            datos = archivo.read()
            # Inicializa la lista vacía donde se guardará cada juego como diccionario
            lista_de_juegos = []
            # Quita espacios/saltos de línea sobrantes al inicio y final, y separa el texto en una lista por cada salto de línea
            lineas = datos.strip().split("\n")
            # Recorre desde el índice 1 hasta el final para saltear la fila 0 (el encabezado del CSV)
            for i in range(1, len(lineas)):
                # Limpia espacios extremos de la línea actual y separa los campos por coma
                valores = lineas[i].strip().split(",")
                # Crea un diccionario convirtiendo cada columna al tipo de dato correspondiente
                biblioteca = {
                    "codigo_identificador":int(valores[0]), # Convierte el código a entero (int)
                    "nombre":valores[1],                  # Mantiene el nombre como texto (str)
                    "genero":valores[2],                  # Mantiene el género como texto (str)
                    "precio":float(valores[3]),           # Convierte el precio a decimal (float)
                    "stock":int(valores[4]),              # Convierte el stock a entero (int)
                    "unidades_vendidas":int(valores[5])   # Convierte las unidades vendidas a entero (int)
                }
                # Agrega el diccionario del juego actual a la lista general
                lista_de_juegos.append(biblioteca)
            # Guarda la lista completa de juegos en la variable de retorno si todo salió bien
            resultado = lista_de_juegos
    # Captura cualquier error (archivo inexistente, conversión inválida, índice fuera de rango, etc.)
    except:
        # Asegura que el resultado sea None si hubo algún fallo
        resultado = None
    # Retorna la lista cargada o None si hubo error
    return resultado

# se crea una funcion llamada guardar_juegos, que recibe la ruta y la lista de juegos y devuelve un booleano
def guardar_juegos(ruta: str, lista_de_juegos: list) -> bool:
    """
    sobrescribe el archivo.CSV con el encabezado y una linea por juego
    parametros:
    -ruta(str): es una ruta relativa del archivo CSV a leer.
    -list: lista de diccionario con los juegos
    retorno:
    -bool: Devuelve True(si pudo guardar datos) o False(si hubo error).
    
    """
    # Asume inicialmente que el guardado será exitoso (True)
    resultado = True
    # Intenta abrir y escribir el archivo; si ocurre un error, pasará al bloque except
    try:
        # Abre el archivo en modo escritura ("w"), sobrescribiendo su contenido anterior si existía
        with open(ruta,"w",encoding="utf-8") as archivo:
            # Escribe la fila de encabezados (ojo: tenés un espacio antes de \n en unidades_vendidas)
            archivo.write("codigo_identificador,nombre,genero,precio,stock,unidades_vendidas \n")
            # Recorre cada índice de la lista de juegos
            for i in range(len(lista_de_juegos)):
                # Obtiene el diccionario correspondiente al juego en la posición i
                biblioteca = lista_de_juegos[i]
                # Formatea los campos del diccionario separados por coma y los escribe como una nueva línea en el CSV
                archivo.write(f"{biblioteca['codigo_identificador']},{biblioteca['nombre']},{biblioteca['genero']},{biblioteca['precio']},{biblioteca['stock']},{biblioteca['unidades_vendidas']}\n")
    # Si ocurre algún error al abrir, escribir o acceder a las claves del diccionario
    except:
        # Marca el resultado como False para indicar que no se pudo guardar
        resultado = False
    # Retorna True si se guardó correctamente o False si hubo error
    return resultado

def contiene_elemento(iterable: str | list, elemento: str) -> bool:
    """
    Verifica si un elemento (caracter o valor) se encuentra dentro de una cadena o de una lista.

    Parametros:
    - iterable (str | list): cadena o lista donde se busca.
    - elemento (str): caracter o valor a buscar.

    Retorno:
    - bool: True si el elemento esta en el iterable, False si no.
    
    """
    retorno = False
    for i in range(len(iterable)):
        if iterable[i] == elemento:
            retorno = True
    return retorno


def es_numero_entero(cadena: str) -> bool:
    """
    Verifica que una cadena este formada unicamente por digitos (0-9).
    No admite signos, espacios ni cadenas vacias.

    Parametros:
    - cadena (str): texto a verificar.

    Retorno:
    - bool: True si todos los caracteres son digitos, False si no.
    
    """
    retorno = len(cadena) > 0
    for i in range(len(cadena)):
        if cadena[i] < "0" or cadena[i] > "9":
            retorno = False
    return retorno


def es_numero_decimal(cadena: str) -> bool:
    """
    Verifica que una cadena represente un numero positivo con o sin decimales.
    Admite digitos y como maximo UN punto como separador decimal.

    Parametros:
    - cadena (str): texto a verificar.

    Retorno:
    - bool: True si es un numero valido, False si no.
    
    """
    retorno = len(cadena) > 0
    cantidad_puntos = 0
    cantidad_digitos = 0
    for i in range(len(cadena)):
        if cadena[i] == ".":
            cantidad_puntos += 1
        elif cadena[i] >= "0" and cadena[i] <= "9":
            cantidad_digitos += 1
        else:
            retorno = False
    if cantidad_puntos > 1 or cantidad_digitos == 0:
        retorno = False
    return retorno


def pedir_nombre(mensaje: str) -> str:
    """
    Pide por consola el nombre de un videojuego y lo valida: entre 3 y 50 caracteres
    y sin comas (la coma es el separador del archivo CSV). Se limpian los espacios de los extremos.

    Parametros:
    - mensaje (str): texto que se le muestra al usuario al pedir el dato.

    Retorno:
    - str: el nombre validado y normalizado.
    
    """
    nombre = input(mensaje).strip()
    while len(nombre) < 3 or len(nombre) > 50 or contiene_elemento(nombre, ","):
        nombre = input("ERROR, el nombre debe tener entre 3 y 50 caracteres y no puede tener comas. Reingrese: ").strip()
    return nombre


def buscar_genero(entrada: str, generos_validos: list) -> str | None:
    """
    Normaliza lo que escribio el usuario (sin importar mayusculas/minusculas ni espacios
    en los extremos) y lo compara con los generos validos.

    Parametros:
    - entrada (str): texto ingresado por el usuario.
    - generos_validos (list): lista de generos permitidos, con su formato correcto.

    Retorno:
    - str: el genero en su formato correcto de la lista si lo encontro.
    - None: si el genero no es valido.
    
    """
    retorno = None
    entrada_normalizada = entrada.strip().lower()
    for i in range(len(generos_validos)):
        if generos_validos[i].lower() == entrada_normalizada:
            retorno = generos_validos[i]
    return retorno


def pedir_genero(mensaje: str, generos_validos: list) -> str:
    """
    Pide por consola el genero de un videojuego hasta que ingrese uno valido.
    Acepta cualquier combinacion de mayusculas/minusculas y devuelve el genero normalizado.

    Parametros:
    - mensaje (str): texto que se le muestra al usuario al pedir el dato.
    - generos_validos (list): lista de generos permitidos, con su formato correcto.

    Retorno:
    - str: el genero validado, tal cual esta escrito en generos_validos.
    
    """
    genero = buscar_genero(input(mensaje), generos_validos)
    while genero == None:
        genero = buscar_genero(input("ERROR, genero invalido. Reingrese: "), generos_validos)
    return genero


def pedir_precio(mensaje: str) -> float:
    """
    Pide por consola un precio y lo valida: debe ser numerico (punto como separador decimal)
    y mayor a 0.

    Parametros:
    - mensaje (str): texto que se le muestra al usuario al pedir el dato.

    Retorno:
    - float: el precio validado.
    
    """
    cadena = input(mensaje).strip()
    while es_numero_decimal(cadena) == False or float(cadena) <= 0:
        cadena = input("ERROR, el precio debe ser un numero mayor a 0 (use punto para los decimales). Reingrese: ").strip()
    return float(cadena)


def pedir_entero_no_negativo(mensaje: str) -> int:
    """
    Pide por consola un numero entero y lo valida: solo digitos, es decir, no puede ser negativo.
    Sirve para el stock, las unidades vendidas y las cantidades a vender.

    Parametros:
    - mensaje (str): texto que se le muestra al usuario al pedir el dato.

    Retorno:
    - int: el numero validado (0 o mayor).
    
    """
    cadena = input(mensaje).strip()
    while es_numero_entero(cadena) == False:
        cadena = input("ERROR, debe ser un numero entero igual o mayor a 0. Reingrese: ").strip()
    return int(cadena)


def pedir_opcion(mensaje: str, opciones_validas: list) -> str:
    """
    Pide por consola una opcion de texto y la normaliza (sin espacios en los extremos y en minusculas).
    Repite el pedido hasta que coincida con alguna de las opciones validas.
    Sirve para el criterio de ordenamiento (nombre, genero, precio) y el sentido (asc, desc).

    Parametros:
    - mensaje (str): texto que se le muestra al usuario al pedir el dato.
    - opciones_validas (list): opciones permitidas, escritas en minusculas.

    Retorno:
    - str: la opcion ingresada, normalizada a minusculas.
    
    """
    opcion = input(mensaje).strip().lower()
    while contiene_elemento(opciones_validas, opcion) == False:
        opcion = input("ERROR, opcion invalida. Reingrese: ").strip().lower()
    return opcion

def  existe_codigo(lista_de_juegos: list , codigo: int) -> bool:
    """
    Verifica la existencia de un juego registrado con el código especificado.
    
    parametros: 
    -lista_de_juegos (list): Una lista de diccionario con los juegos
    -codigo (int): codigo identificador a buscar 
    
    Retorno:
    -bool: Asigná True si existe codigo y False si esta libre
    
    """
    retorno = False
    for i in range(len(lista_de_juegos)):
        if lista_de_juegos[i]["codigo_identificador"] == codigo:
            retorno = True 
    return retorno 

def generar_codigo_unico(lista_de_juegos: list) -> int:
    """
    Produce de manera aleatoria un número de 7 dígitos que no exista dentro del catálogo actual.
    
    parametros: 
    -lista_de_juegos (list): una lista de diccionario donde se generan los codigos
    
    Retorno: 
    -int: genera un nuevo codigo dentro de lista_de_juegos
    
    """
    codigo = random.randint(1000000, 9999999)
    while existe_codigo(lista_de_juegos, codigo):
        codigo = random.randit(1000000, 9999999)
    return codigo
    
def buscar_juego_por_codigo(lista_de_juegos: list, codigo: int) -> dict|None:
    """
    busca en el catalogo actual un juego por su codigo_identificador
    
    parametros:
    -lista_de_juegos (list): una lista de diccion donde se buscan los juegos por su codigo
    -codigo (int): codigo identificador a buscar
    
    Retorno:
    -dict: si encuentra el codigo retorna el diccionario del juego
    -None: si no existe ningun juego con ese codigo
    
    """
    resultado = None
    for i in range(len(lista_de_juegos)):
        if lista_de_juegos[i]["codigo_identificador"] == codigo:
            resultado = lista_de_juegos[i]
    return  resultado

def dar_alta_juego(lista_de_juegos: list, generos_validos: list) -> dict:
    """
    solicita por consola los datos de un nuevo videojuego, los valida, genera un codigo unico
    y lo agrega al catalogo actual

    parametros:
    -lista_de_juegos (list): lista de diccionarios con los juegos del catalogo
    -generos_validos (list): lista de strings con los generos permitidos

    Retorno:
    -dict: diccionario con los datos del nuevo juego cargado
    
    """
    nombre = pedir_nombre(f"Ingrese el nombre del juego (entre 3 y 50 caracteres): ")
    genero = pedir_genero(f"Ingrese el genero del juego ({','.join(generos_validos)}): ", generos_validos)
    precio = pedir_precio(f"Ingrese el precio del juego (debe ser numerico con punto como separador decimal y mayor a 0)")
    stock = pedir_entero_no_negativo(f"Ingrese el stock del juego (solo digitos enteros, o sea no puede ser negativo): ")

    biblioteca = {
        "codigo_identificador": generar_codigo_unico(lista_de_juegos),
        "nombre": nombre,
        "genero": genero,
        "precio": precio,
        "stock": stock,
        "unidades_vendidas": 0
    }
    lista_de_juegos.append(biblioteca)
    return biblioteca

def mostrar_juegos_con_stock(lista_de_juegos: list) -> int:
    """
    muestra en consola en formato de tabla todos los juegos del catalogo que tienen stock mayor a cero

    parametros:
    -lista_de_juegos (list): lista de diccionarios con los juegos del catalogo

    Retorno:
    -int: cantidad de juegos con stock disponible que fueron mostrados
    
    """
    partidas_visibles = 0
    for i in range(len(lista_de_juegos)):
        juego = lista_de_juegos[i]
        if juego ["stock"] > 0:
            if partidas_visibles == 0:
                print(f"{'Codigo':<10}{'Nombre':<52}{'Genero':<12}{'Precio':<14}{'Stock':<6}")
                print("-" * 94)
            print(f"{juego['codigo_identificador']:<10}{juego['nombre']:<52}{juego['genero']:<12}{juego['precio']:<14.2f}{juego['stock']:<6}")
            partidas_visibles += 1
    return partidas_visibles

def pedir_codigo(mensaje: str) -> int:
    """
    solicita por consola un codigo identificador y valida que sea un numero entero de 7 digitos

    parametros:
    -mensaje (str): texto que se le muestra al usuario al pedir el codigo

    Retorno:
    -int: el codigo identificador validado convertido a entero
    
    """
    entrada = input(mensaje).strip()
    while es_numero_entero(entrada) == False or len(entrada) != 7:
        entrada = input("error, el codigo debe tener 7 digitos numericos. Reingrese: ").strip()
    return int(entrada) 

def registrar_venta(biblioteca: dict, cantidad: int):
    """
    descuenta del stock del juego la cantidad vendida y suma esa cantidad a sus unidades vendidas
    si hay stock suficiente

    parametros:
    -biblioteca (dict): diccionario con los datos del juego a vender
    -cantidad (int): cantidad de unidades que se desean vender

    Retorno:
    -bool: True si la venta pudo registrarse, False si la cantidad es menor o igual a 0 o supera el stock
    
    """
    retorno = False
    if cantidad > 0 and cantidad <= biblioteca["stock"]:
        biblioteca["stock"] -= cantidad
        biblioteca["unidades_vendidas"] += cantidad 
        retorno = True 
    return retorno

def realizar_venta(lista_de_juegos: list) -> bool:
    """
    orquesta el proceso interactivo de venta mostrando los juegos disponibles, pidiendo el codigo
    y la cantidad, y actualizando el catalogo si la operacion es valida

    parametros:
    -lista_de_juegos (list): lista de diccionarios con los juegos del catalogo

    Retorno:
    -bool: True si la venta se realizo con exito, False si no hubo stock o los datos ingresados no fueron validos
    
    """
    venta_exitosa = False
    if mostrar_juegos_con_stock(lista_de_juegos) == 0:
        print("No hay juegos con stock disponible.")
    else: False
    codigo = pedir_codigo("Ingrese el código del juego: ")
    biblioteca = buscar_juego_por_codigo(lista_de_juegos, codigo)
    if biblioteca == None or biblioteca["stock"] == 0:
        print("No existe un juego con ese código.")
    else: 
        cantidad = pedir_entero_no_negativo("Ingrese la cantidad a comprar: ")
        if registrar_venta(biblioteca, cantidad):
            venta_exitosa = True
        else:
            print(f"Cantidad inválida. Ingrese un valor entre 1 y {biblioteca['stock']} (stock disponible).")
    return venta_exitosa

def buscar_juego_mas_vendido(lista_de_juegos: list) -> dict | None:
    """
    recorre el catalogo y busca el juego que registra la mayor cantidad de unidades vendidas

    parametros:
    -lista_de_juegos (list): lista de diccionarios con los juegos del catalogo

    Retorno:
    -dict: diccionario del juego con mayor cantidad de unidades vendidas
    -None: si la lista de juegos esta vacia
    
    """
    retorno = None
    for i in range(len(lista_de_juegos)):
        if i == 0 or lista_de_juegos[i]["unidades_vendidas"] > retorno["unidades_vendidas"]:
            retorno = lista_de_juegos[i]
    return retorno

def sumar_unidades_por_genero(lista_de_juegos: list, generos_validos: list) -> list:
    """
    calcula el total de unidades vendidas acumuladas por cada genero valido del catalogo

    parametros:
    -lista_de_juegos (list): lista de diccionarios con los juegos del catalogo
    -generos_validos (list): lista de strings con los generos a contabilizar

    Retorno:
    -list: lista de enteros con las unidades vendidas totales en el mismo orden que generos_validos
    
    """
    unidades = [0] * len(generos_validos) 
    for i in range(len(lista_de_juegos)):
        for j in range(len(generos_validos)):
            if lista_de_juegos[i]["genero"] == generos_validos[j]:
                unidades[j] += lista_de_juegos[i]["unidades_vendidas"]
    return unidades

def buscar_genero_mas_vendido(lista_de_juegos: list, generos_validos: list) -> tuple | None:
    """
    determina cual es el genero con mayor cantidad de unidades vendidas en el catalogo

    parametros:
    -lista_de_juegos (list): lista de diccionarios con los juegos del catalogo
    -generos_validos (list): lista de strings con los generos validos

    Retorno:
    -tuple: par con el nombre del genero mas vendido y su total de unidades vendidas
    -None: si no hay generos validos o si ningun genero tiene ventas registradas
    
    """
    retorno = None
    unidades = sumar_unidades_por_genero(lista_de_juegos,generos_validos)
    indice_mayor = 0
    for i in range(len(unidades)):
        if unidades[i] > unidades[indice_mayor]:
            indice_mayor = i 
    if len(unidades) > 0 and unidades[indice_mayor] > 0:
        retorno = (generos_validos[indice_mayor], unidades[indice_mayor])
    return retorno

def calcular_valor_inventario(lista_de_juegos: list) -> float: 
    """
    calcula el valor monetario total del inventario multiplicando el stock por el precio de cada juego

    parametros:
    -lista_de_juegos (list): lista de diccionarios con los juegos del catalogo

    Retorno:
    -float: suma total del valor del inventario disponible
    
    """
    valor_inventario = 0
   
    for i in range(len(lista_de_juegos)):
       valor_inventario += lista_de_juegos[i]["stock"] * lista_de_juegos[i]["precio"]
    return valor_inventario

def calcular_porcentaje_sin_stock(lista_de_juegos: list) -> float:
    """
    calcula el porcentaje de juegos del catalogo que actualmente tienen stock igual a cero

    parametros:
    -lista_de_juegos (list): lista de diccionarios con los juegos del catalogo

    Retorno:
    -float: porcentaje de juegos sin stock sobre el total del catalogo (0.0 si la lista esta vacia)
    
    """
    retorno = 0.0 #Si la lista está vacía o ningún juego está sin stock, este es el valor que quedará listo para devolver.
    contador_sin_stock = 0#para llevar la cuenta de cuántos juegos tienen stock igual a 0
   
    for i in range(len(lista_de_juegos)):
        if lista_de_juegos[i]["stock"] == 0:
            contador_sin_stock += 1
    if len(lista_de_juegos) != 0:
            retorno = contador_sin_stock * 100 / len(lista_de_juegos)
    return retorno 

def calcular_promedios_precio_por_genero(lista_de_juegos: list, generos_validos: list) ->list:
    """
    calcula el precio promedio de los videojuegos pertenecientes a cada genero valido

    parametros:
    -lista_de_juegos (list): lista de diccionarios con los juegos del catalogo
    -generos_validos (list): lista de strings con los generos validos

    Retorno:
    -list: lista paralela a generos_validos con el promedio de precio (float) o None si no hay juegos de ese genero
    
    """
    acumuladores_precio= [0] * len(generos_validos)
    contadores_juegos = [0] * len(generos_validos)
    promedios = [None] * len(generos_validos)
    for i in range(len(lista_de_juegos)):
        for j in range(len(generos_validos)):
            if lista_de_juegos[i]["genero"] == generos_validos[j]:
                acumuladores_precio[j] += lista_de_juegos[i]["precio"]
                contadores_juegos[0] += 1
    for j in range(len(generos_validos)):
        if contadores_juegos[j] != 0:
            promedios[j] = acumuladores_precio[j] / contadores_juegos[j]
    return promedios

def mostrar_estadisticas(lista_de_juegos:  list, generos_validos: list) -> None:
    """
    Muestra por consola: juego mas vendido, genero con mas unidades vendidas, valor total del
    inventario, porcentaje de juegos sin stock y promedio de precios por genero.

    parametros:
    -lista_de_juegos (list): lista de diccionarios con los juegos
    -generos_validos (list): lista de generos permitidos

    Retorno: No tiene retorno (None).

    """    
    if len(lista_de_juegos) == 0:
        print("No hay juegos cargados paa calcular estadisticas.")
    else:
        mas_vendido = buscar_juego_mas_vendido(lista_de_juegos)
        genero_mas_vendido = buscar_genero_mas_vendido(lista_de_juegos,generos_validos)
        promedios = calcular_promedios_precio_por_genero(lista_de_juegos,generos_validos)
    
        print("=" * 50)
        print("ESTADISTICAS")
        print("=" * 50)

        if mas_vendido["unidades_vendidas"] == 0:
            print(f"Videojuego mas vendido: todavía no se registraron ventas")
        else:
            print(f"Videojuego mas vendido: {mas_vendido["nombre"]}({mas_vendido["unidades_vendidas"]} unidades.)")
        if genero_mas_vendido == None:
            print(f"Genero de videojuego mas vendido: todavía no se registraron ventas")
        else:
            genero, unidades = genero_mas_vendido
            print(f"Genero de videojuego mas vendido: {genero}({unidades} unidades.)")

        print(f"Valor total del inventario: ${calcular_valor_inventario(lista_de_juegos):.2f}")
        print(f"Porcentaje de videojuegos sin stock: {calcular_porcentaje_sin_stock(lista_de_juegos):.2f}%")
        print("Promedios de precio por genero: ")
        for i in range(len(generos_validos)):
            if promedios[i] == None:
                print(f" - {generos_validos}: sin juegos.")
            else:
                print(f" - {generos_validos[i]}: ${promedios[i]:.2f}")
        
def intercambiar_elementos(lista: list, indice_i: int, indice_j: int) -> None:
    """
    Intercambia los valores de dos indices de una lista (swap).

    parametros:
    -lista (list): lista a modificar
    -indice_i (int): primer indice
    -indice_j (int): segundo indice

    Retorno: No tiene retorno (None).

    """
    auxiliar = lista[indice_i]
    lista[indice_i] = lista[indice_j]
    lista[indice_j] = auxiliar

def obtener_clave_orden(biblioteca: dict, criterio: str) -> str | float:
    """
    Obtiene el valor de un juego por el cual se lo compara al ordenar. El nombre y el genero
    se pasan a minusculas para que no importen las mayusculas.

    parametros:
    -biblioteca (dict): diccionario del juego
    -criterio (str): 'nombre', 'genero' o 'precio'

    Retorno:
    -str | float: el nombre o genero en minusculas, o el precio
    """
    retorno = None
    if criterio == "nombre":
        retorno = biblioteca["nombre"].lower()
    elif criterio == "genero":
        retorno = biblioteca["genero"].lower()
    else:
        retorno = biblioteca["precio"]
    return retorno

def debe_intercambiar(juego_a: dict, juego_b: dict, criterio: str, ascendente: bool) -> bool:
    """
    Determina si dos juegos estan en el orden incorrecto segun el criterio y el sentido.
    Si empatan en el criterio, desempata por nombre (en el mismo sentido).

    parametros:
    -juego_a (dict): juego que esta en la posicion anterior
    -juego_b (dict): juego que esta en la posicion posterior
    -criterio (str): 'nombre', 'genero' o 'precio'
    -ascendente (bool): True para orden ascendente, False para descendente

    Retorno:
    -bool: True si hay que intercambiarlos, False si ya estan bien ubicados

    """
    retorno = False
    clave_a = obtener_clave_orden(juego_a,criterio)
    clave_b = obtener_clave_orden(juego_b,criterio)
    if clave_a == clave_b:
        clave_a = juego_a["nombre"].lower()
        clave_b = juego_b["nombre"].lower()
    if ascendente:
        retorno = clave_a > clave_b
    else:
        retorno = clave_a < clave_b
    return retorno 

def ordenar_juegos(lista_de_juegos: list, criterio: str, sentido: str) -> list:
    """
    Ordena los juegos por burbujeo segun un criterio y un sentido. Trabaja sobre una copia:
    la lista original no cambia su orden.

    parametros:
    -lista_de_juegos (list): lista de diccionarios con los juegos
    -criterio (str): 'nombre', 'genero' o 'precio'
    -sentido (str): 'asc' para ascendente o 'desc' para descendente

    Retorno:
    -list: nueva lista con los juegos ordenados
    """
    #Crea una copia superficial (un slice completo) de lista_de_juegos. Así, cuando se reordenen
    #elementos en copia, la lista original que vino de afuera no cambia de orden.
    copia = lista_de_juegos[:]
    ascendente = sentido == "asc"
    for i in range(len(copia) - 1):
        for j in range(i + 1, len(copia)):
            if debe_intercambiar(copia[i], copia[j], criterio, ascendente):
                intercambiar_elementos(copia, i, j)
    return copia
    
def mostrar_catalogo(lista_de_juegos: list) -> None:
    """
    Muestra en formato de tabla todas las caracteristicas de cada juego, en el orden de la lista
    y sin importar su stock.

    parametros:
    -lista_de_juegos (list): lista de diccionarios con los juegos

    Retorno: No tiene retorno (None).

    """
    print(f"{'Codigo':<10}{'Nombre':<52}{'Genero':<12}{'Precio':<14}{'Stock':<8}{'Vendidas':<10}")
    print("-" * 106)
    for i in range(len(lista_de_juegos)):
        juego = lista_de_juegos[i]
        print(f"{juego['codigo_identificador']:<10}{juego['nombre']:<52}{juego['genero']:<12}{juego['precio']:<14.2f}{juego['stock']:<8}{juego['unidades_vendidas']:<10}")