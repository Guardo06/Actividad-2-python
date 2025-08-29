nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
edad = int(input("Ingrese su edad: "))
sexo = input("Ingrese su sexo (Masculino/Femenino): ")

if edad >= 18:
    print(nombre + " " + apellido + "Es mayor de edad ")
else:
    print(nombre + " " + apellido + "Es menor de edad ")

if sexo.lower() == "masculino":
    print("Es un hombre ")
else:
    print("Es una mujer")        