nombre = "fernando"
upper = nombre.upper()
print(nombre)
print(upper) 

capitalizar = nombre.capitalize()
print(capitalizar)

saludo = "hola "+ nombre + " bienvenido al curso de Backend"
print(saludo)

saludoDos = f"Hola {nombre} bienvenido al curso de Backend"
print(saludoDos)


numeroUno = float(input("Ingresa el primer número:"))
numeroDos = float(input("Ingresa el segundo número:"))

print(f"Tu primer número es: {numeroUno}. Y tu segundo número es: {numeroDos}")

print(f"Números sumados: {numeroUno + numeroDos}")
print(f"Números restados: {numeroUno - numeroDos}")
print(f"Números multiplicados: {numeroUno * numeroDos}")
print(f"{numeroUno} + {numeroDos} = {numeroUno + numeroDos}")

contador = 1

while contador <=3:
    print(contador)
    contador += 1

contrasena = "1234"
contrasena_almacenada = "1234"

if contrasena == contrasena_almacenada:
    print("Iniciando sesion")
else:
    print("Contraseña incorrecta, intente de nuevo")



palabra_secreta = str("MAMAHUEVO")
palabra_ingresada = str(input("Ingresa la palabra secreta: "))

if palabra_secreta == palabra_ingresada:
    print("PALABRA ENCONTRADA!")
else:
    print("Palabra incorrecta")



mensaje = str(input("Quien eres?"))

if mensaje.lower() == "fernando":
    print("Buena Fernando")
else:
    print("No eres Fernando!")



