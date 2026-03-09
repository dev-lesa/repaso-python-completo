value = 100 # no puedo poner 100 + "hola"
type_value = type(value)
print(value)
print(type_value)

value = str(value) + " hola" # ahora si puedo concatenar porque value es un string
type_value = type(value)
print(value)
print(type_value)

value = "100" # ahora value es un string
type_value = type(value)
print(value)
print(type_value)

# convertir un string a un numero entero
value = int(value) + 100 
print(value)
type_value = type(value)
print(type_value)

value = "100.5" # ahora value es un string
type_value = type(value)
print(value)
print(type_value)

#convertir un string a float
value = float(value) + 100
print(value)
type_value = type(value)
print(type_value)

#pasar float a int
value = int(value) # esto no es recomendable porque se pierde la parte decimal, es mejor usar round() para redondear el numero
print(value)
type_value = type(value)
print(type_value)

#pasar int a float
value = float(value)
print(value)
type_value = type(value)

#pasar un numero a string
value = str(value) + " es un numero"
print(value) 
type_value = type(value)
print(type_value)
