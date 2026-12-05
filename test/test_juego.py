from app.juego import nivel_facil, nivel_medio, nivel_dificil
from app import juego

def test_nivel_facil_ganar(monkeypatch,capsys):
    
    #Given: Se simula que el numero ganador es 5 y el usuario elige 5
    monkeypatch.setattr(juego.random, "randint", lambda a, b: 5) 
    monkeypatch.setattr(juego, "pedir_numero_facil", lambda: 5) 

    #When: Se llama a la funcion nivel_facil y se crea un objeto para capturar la salida
    nivel_facil()
    captured = capsys.readouterr()

    #Then: Se espera que la salida contenga "Ganaste"
    assert "Ganaste" in captured.out

def test_nivel_facil_perder(monkeypatch,capsys):
    #Given: Se simula que el numero ganador es 5 y el usuario elige 3
    monkeypatch.setattr(juego.random, "randint", lambda a, b: 5)
    monkeypatch.setattr(juego, "pedir_numero_facil", lambda: 3) 

    #When: Se llama a la funcion nivel_facil y se crea un objeto para capturar la salida
    nivel_facil()
    captured = capsys.readouterr()

    #Then: Se espera que la salida contenga "Perdiste,ya no tienes mas intentos"
    assert "Perdiste,ya no tienes mas intentos" in captured.out

def test_nivel_medio_ganar(monkeypatch,capsys):
    #Given: Se simula que el numero ganador es 25 y el usuario elige 25
    monkeypatch.setattr(juego.random, "randint", lambda a, b: 25)
    monkeypatch.setattr(juego, "pedir_numero_medio", lambda: 25) 

    #When: Se llama a la funcion nivel_medio y se crea un objeto para capturar la salida
    nivel_medio()
    captured = capsys.readouterr()

    #Then: Se espera que la salida contenga "Ganaste"
    assert "Ganaste" in captured.out

def test_nivel_medio_perder(monkeypatch,capsys):
    #Given: Se simula que el numero ganador es 25 y el usuario elige 30
    monkeypatch.setattr(juego.random, "randint", lambda a, b: 25)
    monkeypatch.setattr(juego, "pedir_numero_medio", lambda: 30) 

    #When: Se llama a la funcion nivel_medio y se crea un objeto para capturar la salida
    nivel_medio()
    captured = capsys.readouterr()

    #Then: Se espera que la salida contenga "Perdiste,ya no tienes mas intentos"
    assert "Perdiste,ya no tienes mas intentos" in captured.out

def test_nivel_dificil_ganar(monkeypatch,capsys):
    #Given: Se simula que el numero ganador es 50 y el usuario elige 50
    monkeypatch.setattr(juego.random, "randint", lambda a, b: 50)
    monkeypatch.setattr(juego, "pedir_numero_dificil", lambda: 50) 

    #When: Se llama a la funcion nivel_dificil y se crea un objeto para capturar la salida
    nivel_dificil()
    captured = capsys.readouterr()

    #Then: Se espera que la salida contenga "Ganaste"
    assert "Ganaste" in captured.out

def test_nivel_dificil_perder(monkeypatch,capsys):
    #Given: Se simula que el numero ganador es 50 y el usuario elige 30
    monkeypatch.setattr(juego.random, "randint", lambda a, b: 50)
    monkeypatch.setattr(juego, "pedir_numero_dificil", lambda: 30) 

    #When: Se llama a la funcion nivel_dificil y se crea un objeto para capturar la salida
    nivel_dificil()
    captured = capsys.readouterr()

    #Then: Se espera que la salida contenga "Perdiste,ya no tienes mas intentos"
    assert "Perdiste,ya no tienes mas intentos" in captured.out