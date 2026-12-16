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
            return "Has ganado"
        else :
            num_intentos -=1   
            print(f"Ese no es, te quedan {num_intentos} intentos")


    print("Perdiste,ya no tienes mas intentos")
    return "Has perdido"

def nivel_facil():
    return jugar_nivel(6,pedir_numero_facil,10)

def nivel_medio():
    return jugar_nivel(4,pedir_numero_medio,50)

def nivel_dificil():
    return jugar_nivel(2,pedir_numero_dificil,100)