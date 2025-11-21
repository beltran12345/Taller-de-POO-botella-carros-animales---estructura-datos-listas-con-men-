from clase_hija_animal_gato import Animal_Gato
from clase_hija_animal_perro import Animal_Perro
from base_datos_animales import base_datos_animales  

data = base_datos_animales()

def ingresar_animal():
    print("\n nuevo animal ingresar")
    print("1) animal domestico perro")
    print("2) animal domestico gato")
    opciones = input("seleccionar opcion: ")
    nombre = input("nombre: ")
    edad = input("edad: ")
    habitat = input("habitat: ")
    dieta = input("dieta: ")
    tamaño = input("tamaño: ")
    color = input("color: ")
    
    if opciones == "1":
        que_caza = input("que caza: ")
        ingresando = Animal_Gato(nombre,
            edad,
            habitat,
            dieta,
            tamaño,
            color,
            que_caza,
            )
        
    elif opciones == "2":
        genero = input("genero: ")
        ingresando = Animal_Perro(nombre,
            edad,
            habitat,
            dieta,
            tamaño,
            color,
            genero,
            )
    else:
        print("no existe esta opcion")
        return 
    
    data.ingresar_animal(ingresando)
    

def mostrar_animal():
    print("\n animal ingresado:............ ")
    data.mostar_informacion()

def eliminar_animal():
    mostrar_animal()
    try:
        indice = int(input("\ningresar numero de animal a eliminar"))
        data.eliminar_animal(indice)
    except ValueError:
        print("no existe este animal, ingresa un numero valido")
    

def fin_programa():
    print("fin de programa")


while True:
    print("\n menu")
    print("1) ingresar nuevos animales")
    print("2) mostrar nuevos animales")
    print("3) eliminar")
    print("4) cerrar")
    opcion = input ("seleccionar una opcion: ")
    if opcion == "1":
        ingresar_animal()
    elif opcion == "2":
        mostrar_animal()
    elif opcion == "3":
        eliminar_animal()
    elif opcion == "4":
        fin_programa()
        break
    else:
        print("no existe esta opcion")
