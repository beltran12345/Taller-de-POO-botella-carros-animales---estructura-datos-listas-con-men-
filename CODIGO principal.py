# CODIGO  PrINCIPAL
from Botella_Plastico import BotellaPlastico
from Botella_Vidrio import BotellaVidrio
import Base_Datos

def registrar_botella():
    print("\n--- Registrar nueva botella ---")
    tipo = input("Tipo de botella (plastico/vidrio): ").strip().lower()

    contener = input("¿Contiene líquidos? (sí/no): ")
    vertido = input("¿Facilita el vertido? (sí/no): ")
    cierre = input("¿Tiene cierre hermético? (sí/no): ")
    transporte = input("¿Es fácil de transportar? (sí/no): ")
    manejo = input("¿Es de fácil manejo? (sí/no): ")
    compat = input("¿Compatible con bebidas frías y calientes? (sí/no): ")
    reut = input("¿Es reutilizable? (sí/no): ")
    trans = input("¿Es transparente? (sí/no): ")

    if tipo == "plastico":
        nueva = BotellaPlastico(contener, vertido, cierre, transporte, manejo, compat, reut, trans)
    elif tipo == "vidrio":
        nueva = BotellaVidrio(contener, vertido, cierre, transporte, manejo, compat, reut, trans)
    else:
        print("Tipo no válido.")
        return

    info = nueva.mostrar_info()
    info["tipo"] = tipo
    info["material"] = nueva.material()
    info["capacidad"] = nueva.capacidad()
    info["forma"] = nueva.forma()
    info["diseño"] = nueva.diseño()
    info["tapa"] = nueva.tapa()
    info["grabados"] = nueva.grabados()

    Base_Datos.botellas.append(info)
    Base_Datos.guardar_datos()
    print(" Botella registrada correctamente.")


def mostrar_botellas():
    print("\n--- Botellas registradas ---")
    if not Base_Datos.botellas:
        print("No hay botellas registradas.")
    else:
        for i, b in enumerate(Base_Datos.botellas, 1):
            print(f"\n{i}. Tipo: {b['tipo'].capitalize()}")
            for clave, valor in b.items():
                if clave != "tipo":
                    print(f"   {clave}: {valor}")


def eliminar_botella():
    mostrar_botellas()
    try:
        idx = int(input("\nIngrese el número de la botella a eliminar: ")) - 1
        if 0 <= idx < len(Base_Datos.botellas):
            eliminada = Base_Datos.botellas.pop(idx)
            Base_Datos.guardar_datos()
            print(f" Botella eliminada: {eliminada['tipo'].capitalize()}")
        else:
            print("Número fuera de rango.")
    except ValueError:
        print("Entrada inválida.")


def menu():
    while True:
        print("\n===== MENÚ DE BOTELLAS =====")
        print("1. Registrar botella")
        print("2. Mostrar botellas")
        print("3. Eliminar botella")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_botella()
        elif opcion == "2":
            mostrar_botellas()
        elif opcion == "3":
            eliminar_botella()
        elif opcion == "4":
            print(" Saliendo del programa...")
            break
        else:
            print(" Opción no válida.")


if __name__ == "__main__":
    menu()
