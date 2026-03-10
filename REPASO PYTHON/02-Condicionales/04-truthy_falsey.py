# Truthe (verdaderos)
print(bool(True)) # True
print(bool(1)) # True
print(bool("1.1")) # True
print(bool(123)) # True
print(bool(-1)) # True
print(bool("hola")) # True
print(bool(1j)) # True
print(bool([1,2,3])) # True
print(bool((1,2,3))) # True
print(bool({1,2,3})) # True
print(bool({"nombre": "Luis"})) # True

# Falsey (falsos)
print(bool(False)) # False
print(bool(0)) # False
print(bool(0.0)) # False
print(bool(0j)) # False
print(bool("")) # False
print(bool([])) # False
print(bool(())) # False
print(bool({})) # False
print(bool(None)) # False
