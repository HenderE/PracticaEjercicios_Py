#pedimos datos
usuario = input("Ingresa tu usuario: ")
contraseña = input("Ingresa tu contraseña: ")

#validacion y condicionales
if usuario == "admin" and contraseña == "1234":
    print("Acceso concedido")
else:
    print("Accesso denegado")
