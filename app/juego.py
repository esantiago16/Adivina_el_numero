
import random

from app.validaciones import (
    validar_pedir_numero,
    pedir_numero
)

def jugar_nivel(intentos,numero_final_rango):
    
    numero_secreto = random.randint(1,numero_final_rango)
    num_intentos = intentos

    while num_intentos > 0 :
        num_input = pedir_numero(numero_final_rango)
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
    return jugar_nivel(6,10)

def nivel_medio():
    return jugar_nivel(4,50)

def nivel_dificil():
    return jugar_nivel(2,100)