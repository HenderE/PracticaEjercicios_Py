#pedimos datos
numero1 = int(input("Ingresa un numero: "))
numero2 = int(input("Ingreso el segundo numero: "))

if numero1 > numero2:
    print(f"El numero mayor es {numero1}")
elif numero2 > numero1:
    print(f"El numero mayor es {numero2}")
else:
    print("Los numeros son iguales")