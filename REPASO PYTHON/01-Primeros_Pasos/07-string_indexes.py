name = "Luis"
print(name) # Luis
print(name[0]) # L
print(name[1]) # u
print(name[2]) # i
print(name[3]) # s

print(name[-1]) # s  Con el indice negativo se cuenta desde el final de la cadena, por lo que -1 es el ultimo caracter, -2 es el penultimo, etc.
#[Start:Stop] 
print(name[1:4]) # uis

#[Start:Stop:stepover]
print(name[0:5:2]) # Li

large_name = "Luiz Sanchez"
print(large_name[0:10:2]) # Li ac



# como pueod poner mi nombre alrevez
name1 = "luiz"
reversed_name1 = name1[::-1] # :: es toda la cadena
reversed_name2 = name1[3:-5:-1] #

print(reversed_name1) 
print(reversed_name2) 
