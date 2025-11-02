# Parte 1 - Repaso de conceptos básicos de Python

# 1 - Varibles y tipos de datos:

nombre_empresa = "TechSolutions"
anho_fundacion = 2010

print(f"Tipo de nombre_empresa: {type(nombre_empresa)}, tipo de anho_fundacion: {type(anho_fundacion)}")

# 2 - Estructuras de control:

def estructuraControl():
    numero_ingresado = input("Ingresa un número: ")
    if (int(numero_ingresado) > 0):
        print(f"Has ingresado el número {numero_ingresado}, es positivo!")
    elif(int(numero_ingresado) < 0):
        print(f"Has ingresado el número {numero_ingresado}, es negativo!")
    else:
        print(f"Has ingresado el número {numero_ingresado}, es 0!")

estructuraControl()

# 3 - Funciones

def calcular_iva(precio_producto):
    return precio_producto * 1.21

print(calcular_iva(100))

# 4 - Listas y diccionarios

lista_empleados = ["Ana", "Carlos", "Maria", "Luis"]

lista_empleados.append("Pedro")

info_empleado = {"Nombre": "John", "Apellido": "Doe", "Edad": 21, "Departamento": "Ventas"}

print(info_empleado["Departamento"])

# Parte 2 - Repaso de ejercicios completos

# 5 - Programación orientada a objetos

class Producto(object):
    
    def __init__(self, nombre, precio, cantidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad 

    def calcular_total(cls):
        return cls.precio * cls.cantidad

    def aumentar_cantidad(cls, cantidadAumentar):
        return cls.cantidad + cantidadAumentar

    def disminuir_cantidad(cls, cantidadDisminuir):
        return cls.cantidad - cantidadDisminuir

producto_instancia = Producto(nombre="Producto 1", precio=100, cantidad=20)

print(producto_instancia.calcular_total())
print(producto_instancia.aumentar_cantidad(20))
print(producto_instancia.aumentar_cantidad(10))

# 6 - Manejo de archivos

import os

carpeta = os.path.dirname(os.path.abspath(__file__))
archivo = os.path.join(carpeta, 'empleados.txt')