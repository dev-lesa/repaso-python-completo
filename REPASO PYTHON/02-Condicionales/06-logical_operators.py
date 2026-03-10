# evaluar conificones
# and
print(True and True) # True
print(True and False) # False
print(False and True) # False
print(False and False) # False

# or
print(True or True) # True
print(True or False) # True
print(False or True) # True
print(False or False) # False

# not
print(not True) # False
print(not False) # True

# and
age = 25
licensed = True

if age >=18 and licensed:
    print("Puedes manejar")

# or
is_student = False
membership = True

if is_student or membership:
    print("Tienes descuento")
    
# not
is_admin = False

if not is_admin:
    print("No tienes acceso de administrador")