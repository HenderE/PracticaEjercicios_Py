#pedimos datos
sueldo_mensual = float(input("Ingresa tu sueldo mensual: "))
impuesto = 0 

#condicionales
if sueldo_mensual < 1500000:
    impuesto = 0
elif 1500000 <= sueldo_mensual <= 3000000:
    impuesto = sueldo_mensual * 0.05
else:
    impuesto = sueldo_mensual * 0.10

#calculo
sueldo_neto = sueldo_mensual - impuesto

#mostramos al usuario
print(f"De impuesto pagas ${impuesto}")
print(f"Tu sueldo neto es ${sueldo_neto}")
