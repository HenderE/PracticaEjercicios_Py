#pedimos datos
nota1 = float(input("Ingresa tu primera nota: "))
nota2 = float(input("Ingresa tu primera nota: "))
nota3 = float(input("Ingresa tu primera nota: "))

#calculo
promedio = (nota1 + nota2 + nota3) / 3

#mostramos al usuario promedio
print(f"Tu promedio es de {promedio:,.2f}")

#condicionales
if promedio >= 60:
    print("Aprobaste")
elif 55 <= promedio <= 59:
    print("Habilitación")
else:
    print("Reprobaste")


