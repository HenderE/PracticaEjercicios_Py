#pedimos datos al usuario
precio_producto = float(input("Ingresa el precio de tu producto: "))

#iva y calculo
iva = 0.10
preciosi_100 = precio_producto * iva
precio_final = precio_producto - preciosi_100

#usamos condicionales
if precio_producto > 100000:
    print(f"Tu precio supera los $100.000 y aplicas a un 10% de descuento, el total de tu compra seria de ${precio_final:,.2f}")
else:
    print(f"El precio de tu producto es {precio_producto:,.2f}")