def saludar():
    print("hola, bienvenido a formacion")


def llego_tarde(aprendiz:str):
    respuesta= f"el aprendiz {aprendiz} llego tarde "
    return respuesta


def dividir(a, b):
    return a/b

def multiplicar (m1, m2, m3, m4):
    return m1 * m2 * m3 * m4

def operar_numeros(n2, n3, n4, n1=1):
    return n1 + (n4*n2) - (n1+n3)
    

saludar()

print (llego_tarde("nikol"))
print (llego_tarde("robert"))
print (dividir (10,2))
resultado =multiplicar(m4=2, m1=3, m2=1,m3=1)
print (resultado)
resultado = operar_numeros(n2=3, n3=2, n4=4)
print (resultado)