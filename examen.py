import funciones
ruta_archivo = "juegos.csv"
generos_validos = ["RPG","Deportes","Carreras","Aventura","Estrategia"]
criterios_orden = ["nombre","genero","precio"]
sentidos_orden = ["asc", "desc"]
 

menu = """
========TIENDA DE VIDEOJUEGOS========
1) Alta de videojuego
2) Registrar una venta
3) Consultar estadisticas
4) Mostrar catalogo ordenado
5) Salir
seleccione una opcion: """
lista_de_juegos = funciones.cargar_juegos(ruta_archivo)
if lista_de_juegos == None:
    print(f"ERROR, no se pudo cargar el archivo {ruta_archivo}.")
else:
    while True:
        opcion = input(menu).strip()
        match(opcion):
            case "1":
                biblioteca = funciones.dar_alta_juego(lista_de_juegos, generos_validos)
                if funciones.guardar_juegos(ruta_archivo, lista_de_juegos):
                    print(f"Juego dado de alta con el codigo {biblioteca['codigo_identificador']}.")
                else:
                    print("ERROR, no se pudo actualizar el archivo.")
            case "2":
                if funciones.realizar_venta(lista_de_juegos):
                    if funciones.guardar_juegos(ruta_archivo, lista_de_juegos):
                        print("Venta registrada con exito.")
                    else:
                        print("ERROR, no se pudo actualizar el archivo.")
            case "3":
                funciones.mostrar_estadisticas(lista_de_juegos, generos_validos)
            case "4":
                if len(lista_de_juegos) == 0:
                    print("No hay juegos cargados.")
                else:
                    criterio = funciones.pedir_opcion("Ordenar por (nombre / genero / precio): ", criterios_orden)
                    sentido = funciones.pedir_opcion("Sentido (asc / desc): ", sentidos_orden)
                    catalogo_ordenado = funciones.ordenar_juegos(lista_de_juegos, criterio, sentido)
                    funciones.mostrar_catalogo(catalogo_ordenado)
            case "5":
                print("Programa terminado.")
                break
            case _:
                print("Opcion Incorrecta")