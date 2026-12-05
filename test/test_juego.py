from app.juego import nivel_facil, nivel_medio, nivel_dificil
from app import juego

def test_nivel_facil_ganar(monkeypatch,capsys):

    monkeypatch.setattr(juego.random, "randint", lambda a, b: 5) #numero ganador
    monkeypatch.setattr(juego, "pedir_numero_facil", lambda: 5) #Numero que elige el usuario

    nivel_facil()
    captured = capsys.readouterr()
    
    assert "Ganaste" in captured.out

