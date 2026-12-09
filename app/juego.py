from ast import While
import random

from app.validaciones import (
    pedir_numero_dificil,
    pedir_numero_facil,
    pedir_numero_medio,
    validar_pedir_numero,
)

def jugar_nivel(intentos,funcion_input_numero,numero_final_rango):
    
    numero_secreto = random.randint(1,numero_final_rango)
    num_intentos = intentos

    while num_intentos > 0 :
        num_input = funcion_input_numero()
        if not validar_pedir_numero(num_input,1, numero_final_rango) :
            print("Numero fuera de rango, vuelve a intentarlo")
            continue 

        if numero_secreto == num_input:
            print("Ganaste")
            break
        else :
            num_intentos -=1   
            print(f"Ese no es, te quedan {num_intentos} intentos")

    if num_intentos < 1 :
        print("Perdiste,ya no tienes mas intentos")

def nivel_facil():
    facil = random.randint(1,10)
    intentos = 6    
    while intentos > 0 :
        numero = pedir_numero_facil()
        if not validar_pedir_numero(numero, 1, 10):
            print("Numero fuera de rango, vuelve a intentarlo")
            continue

        if numero == facil:
            print("Ganaste")
            break
        else:
            print(f"Ese no es, te quedan {intentos-1} intentos")
            intentos -=1

        if intentos < 1 :   
            print("Perdiste,ya no tienes mas intentos")

def nivel_medio():
    medio = random.randint(1,50)
    intentos = 4
    while intentos > 0 :
        numero = pedir_numero_medio()
        if not validar_pedir_numero(numero, 1, 50):
            print("Numero fuera de rango, vuelve a intentarlo")
            continue

        if numero == medio:
            print("Ganaste")
            break
        else:
            print(f"Ese no es, te quedan {intentos-1} intentos")
            intentos-=1

        if intentos < 1 :
            print("Perdiste,ya no tienes mas intentos")

def nivel_dificil():
    dificil = random.randint(1,100)
    intentos = 2    
    while intentos > 0 :
        numero = pedir_numero_dificil()
        if not validar_pedir_numero(numero, 1, 100):
            print("Numero fuera de rango, vuelve a intentarlo")
            continue

        if numero == dificil:
            print("Ganaste")
            break
        else:
            print(f"Ese no es, te quedan {intentos-1} intentos")
            intentos -=1

        if intentos < 1 :
            print("Perdiste,ya no tienes mas intentos")