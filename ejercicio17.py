#pedimos datos
recorrido = int(input("Ingresa KM recorridos del taxi: "))
tiempo = int(input("Ingresa cuantos minutos duró el recorrido: "))


#aplicamos cobro
cobromen_10 = 5000
cobro_km = 800


#condicionales
if tiempo < 10:
    print(f"Tu valor a pagar es ${cobromen_10:,.2f}") 
else:
    print(f"Tu valor a pagar es ${cobro_km * recorrido:,.2f}")


