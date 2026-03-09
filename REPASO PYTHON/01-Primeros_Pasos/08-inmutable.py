# que es inmutabilidad?
# signfica que algo no puede ser cambiado

name = "luis"
print(name) # luis
name = "eduardo"
print(name) # eduardo

# name[0] = "L"  esto no se puede hacer porque las cadenas de texto son inmutables

modificated_name = "L" + name[1:]
print(modificated_name) # Lduardo
