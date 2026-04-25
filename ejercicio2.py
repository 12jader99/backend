import time

def decorador(funcion):
    def nueva_funcion():
        hora_inicio = time.time()  # guarda el tiempo inicial
        print("Hora de inicio:", time.strftime("%H:%M:%S"))

        funcion()

        hora_fin = time.time()  # guarda el tiempo final
        print("Hora de fin:", time.strftime("%H:%M:%S"))

        duracion = hora_fin - hora_inicio
        print("Tiempo que se demoró:", duracion, "segundos")

    return nueva_funcion

@decorador
def saludar():
    print("Hola")
    time.sleep(2)  # simula que la función tarda 2 segundos

saludar()