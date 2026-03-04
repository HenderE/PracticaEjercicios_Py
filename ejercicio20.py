#pedimos datos
edad = int(input("Ingresa tu edad: "))
estrato = int(input("Ingresa tu estrato: "))

#condicionales
if edad >= 18 and edad <= 25 and estrato >= 1 and estrato <= 3:
    print("Aplicas para el subsidio")
else:
    print("No aplicas para el subsidio")