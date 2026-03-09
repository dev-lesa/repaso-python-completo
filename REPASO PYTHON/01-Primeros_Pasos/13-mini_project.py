# reciba de forma dinamica el nombre, el año de nacimeiento, correo y contraeña

name = input("ingrese su nombre ")
birth_year = input("ingrese su año de nacimiento ")
email = input("ingrese su correo ")
password = input("ingrese su contraseña ")

message = f'''
    Nombre : {name}
    Email : {email}
    Tendras {2028 - int(birth_year)} años en el año 2028
    Tu contraseña es : {password.replace(password, "*" * len(password))}
'''
print(message)