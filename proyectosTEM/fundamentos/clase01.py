print("Hola mundo desde python")
#varaibles numericos
edad = 25         # entero
altura = 1.70     # foat
bandera = True    # Booleano
nombre = "Bladimir Villca"  # String

#Primera forma de imprimir

print("\n print traicional")
print("----------------")
print("Mi nombre es: ",nombre)
print("Mi edad es: ",edad)
print("Mi altura es: ",altura)
print("estoy vivo:", bandera)

#entrada de datos
print("\n Entrada de datos")
print("-------------------")
nombre = input("Ingresa tu nombre: ")
edad = int(input("Ingresa tu edad: "))
altura = float(input("Ingresa tu altura: "))
bandera = input("Estas vivo? (True/False):")

#segunda forma de imprimir
print("\n print moderna")
print("----------------")
print(f"Min nombre es: {nombre}")
print(f"Mi edad es: {edad}")
print(f"Mi altura es: {altura}")
print(f"Estoy vivo: {bandera}")