def saludar():
    return "Hola"

def ejecutar(funcion):
    return funcion()

def despedir():
    return "chao"

print(ejecutar(saludar))
print(ejecutar(despedir))