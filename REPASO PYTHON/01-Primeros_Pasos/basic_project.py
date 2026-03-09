CURRENT_YEAR = 2026
POWER_MULTIPLIER = 5

name = input("ingrese su nombre completo")
birth_year = input("ingrese su año de nacimiento")
height = input("ingrese su estatura en cm")
acces_phrase = input("ingrese una frase de acceso")

age = CURRENT_YEAR - int(birth_year)
meeter_height = round((int(height) / 100),2)
power_level = abs((age // 2)**POWER_MULTIPLIER)

secret_name = (name[0:3] + name[-3:][::-1]).upper()
censored_name = name.replace("a","X")

agent_profile = f"""
    Nombre original : {censored_name}
    Nombre secreto : {secret_name}
    
    Edad : {age}
    Estatura : {meeter_height} 
    Nivel de poder : {power_level}
    
    Frase de acceso : {"*" * len(acces_phrase)}
"""

print(agent_profile)