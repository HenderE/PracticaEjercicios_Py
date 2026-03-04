#pedimos datos
ancho = float(input("Ingresa el ancho de un cuarto en Metros: "))
largo = float(input("Ingresa el largo de un cuarto en Metros: "))

#calculamos
area = ancho * largo

#condicionales
if area < 12:
    print("El area es pequeña")
elif area >= 12 and area <= 20:
    print("El area es mediana")
else:
    print("El area es grande")

#mostramos al usuario el area
print(f"Tu area es de {area}m²")