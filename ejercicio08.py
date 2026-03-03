#pedimos datos al usuario
parcial1 = float(input("Ingresa la primera nota de tu parcial: "))
parcial2 = float(input("Ingresa la segunda nota de tu parcial: "))
parcial3 = float(input("Ingresa la tercera nota de tu parcial: "))

#calculamos
calculo_parcial = (parcial1 + parcial2 + parcial3) / 3

#mostramos
print(f"Tu promedio es {calculo_parcial:,.2f}")