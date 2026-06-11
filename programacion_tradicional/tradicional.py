# Gestión de una mascota utilizando funciones y variables

def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie o raza de la mascota: ")
    edad = input("Ingrese la edad de la mascota: ")

    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    print("\n--- INFORMACIÓN DE LA MASCOTA ---")
    print("Nombre:", nombre)
    print("Especie/Raza:", especie)
    print("Edad:", edad, "años")


# Programa principal
nombre, especie, edad = registrar_mascota()
mostrar_mascota(nombre, especie, edad)
