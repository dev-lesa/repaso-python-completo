# Concatenacion de strings
name = "Luiz"
lastname = "Sanchez"

#full_name = name + " " + lastname 
full_name = f"{name} {lastname}" # f-string es una forma mas moderna y eficiente de concatenar strings, se recomienda usarla en lugar del operador + o el metodo format
print(full_name)

message = f"Hola {name} {lastname}, bienvenido a Python" 
print(message)

