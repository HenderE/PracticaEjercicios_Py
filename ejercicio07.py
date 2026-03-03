#Pedimos datos al usuario
horas_trabajo = int(input("Ingresa cuantas horas trabajaste esta semana: "))
pago_hora = float(input("Ingresa cuanto dinero ganas por hora: "))

#calculamos salario semanal
pagos = pago_hora * horas_trabajo

#mostramos al usuario
print(f"Semanalmente estas ganando {pagos:,.2f}")
