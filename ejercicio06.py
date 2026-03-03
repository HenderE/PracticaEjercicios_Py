#pedimos datos
precio_producto = float(input("Ingresa el precio del producto: "))

# definimos y calculamos iva
valor_iva = precio_producto * 0.19
precio_final = precio_producto + valor_iva

#mostramos valor del iva y precio final
print(f"Tu valor del iva es de {valor_iva:,.2f} y el precio final es ${precio_final:,.2f}")
