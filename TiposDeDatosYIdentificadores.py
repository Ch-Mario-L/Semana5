# Programa que calcula el área de un rectángulo
# El usuario ingresa la base y la altura, y el programa muestra el área.
# También verifica si el área es mayor a un valor determinado.

# Solicitar datos al usuario (tipo float)
base_rectangulo = float(input("Ingrese la base del rectángulo: "))
altura_rectangulo = float(input("Ingrese la altura del rectángulo: "))

# Cálculo del área (tipo float)
area_rectangulo = base_rectangulo * altura_rectangulo

# Mostrar el resultado (uso de string)
print("El área del rectángulo es:", area_rectangulo)

# Uso de un dato boolean
area_grande = area_rectangulo > 50

# Mostrar resultado lógico
if area_grande:
    print("El área es considerada grande.")
else:
    print("El área es considerada pequeña.")

# Uso de entero (integer)
cantidad_lados = 4
print("Un rectángulo tiene", cantidad_lados, "lados.")
