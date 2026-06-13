# ejemplo
# peliculas = {
#     "Titanic": ["Drama", 1997, [7, 6, 7]],
#     "Avatar": ["Ciencia Ficcion", 2009, [5, 6]]
# }

import funciones as fn
while True:
    # menu cine
    print("#####Menu peliculas######")
    print("1. Registrar película")
    print("2. Mostrar películas")
    print("3. Buscar película")
    print("4. Agregar calificación")
    print("5. Ver promedios")
    print("6. Película mejor evaluada")
    print("7. Eliminar película")
    print("8. Salir")
    
    while True:
        try:
            opcion=int(input("Ingrese una opcion"))
            break
        except ValueError:
            print("Error, solo puede ser numero del 1 al 8")
    
    if opcion==1:
        print("1. Registrar película")
    elif opcion==2:
        print("2. Mostrar películas")
    elif opcion==3:
        print("3. Buscar película")
    elif opcion==4:
        print("4. Agregar calificación")
    elif opcion==5:
        print("5. Ver promedios")
    elif opcion==6:
        print("6. Película mejor evaluada")
    elif opcion==7:
        print("7. Eliminar película")
    elif opcion==8:
        print("8. Salir")
        break
    else:
        print("Opcion invalida intentelo nuevamente")