# JUEGO ADIVINA MI NUMERO
'''
Juego desarrollado por: Christian Delgado
Fecha: 18 de febrero de 2026
Materia: Arquitectura de software
Profesor: Christian Delgado
'''
# INICIALIZAR EL SISTEMA (CARGAR EL JUEGO)
# Importar librerias y definir variables globales
import random # random permite generar numeros aleatorios
# Genera un numero aleatorio entre 1 y 100
numeroSecreto = random.randint(1, 100)
# mensaje de bienvenida
print("Bienvenido al juego Adivina Mi Numero!")

# INICIAR EL CICLO PRINCIPAL DEL JUEGO
# Recibir entrada -> procesar entrada -> generar salida
while True:     # definir un ciclo "infinito"
    # recibir entrdada del jugador
    entrada = input("Escribe un numero entre 1 y 100: ")

    # procesar la entrada
    # intentar convertir la entrada a un numero entero
    try:
        # la clase int() es para convertir 
        numeroJugador = int(entrada)
    # Cuando hay error se lanza ecxept
    except ValueError:
        print("Por favor, ingresa un numero valido.")
        continue # volver al inicio del ciclo

    # preparar la salida segun los casos del juego
    # caso 1: adivino el numero
    if numeroJugador == numeroSecreto:
        print("Felicidades! Adivinaste el numero secreto!")
        break # salir del ciclo while, FIN DEL JUEGO

    # caso 2: numero equivocado
    print("Numero incorrecto. Intenta de nuevo.")

# FIN DEL JUEGO
print("Gracias por jugar, hasta la proxima!")