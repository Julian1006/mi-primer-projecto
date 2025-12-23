import random
elementos= "+-/*!&$#l?=@<>abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
tamano = int(input("Introduce la cantidad de caracteres para la contraseña: "))

password = ""
for i in range(tamano):
    password += random.choice(elementos)

print( "tu nueva contrasena es ",password)