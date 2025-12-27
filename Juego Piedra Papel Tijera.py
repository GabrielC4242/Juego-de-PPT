from dataclasses import asdict


nombre1 = input("Como se llama el player1?")
nombre2 = input("Como te llamasjugador 2?")



jugador1 = input("Hola Jugador 1 elegi entre Piedra, Papel o Tijera:  ")
jugador2 = input("Hola Jugador 2 elegi entre Piedra, Papel o Tijera:  ")


if jugador1 == jugador2:
    print("Ha sido un empate, intentalo de nuevo!")
elif (jugador1 == "Piedra" and jugador2 == "tijera") or (jugador1 == "papel" and jugador2 == "piedra") or (jugador1 == "tijera" and jugador2 == "papel"):
    print (nombre1,  " ha sido victorioso perroo!!!!")
else:
    print( "Gano", nombre2,  "papuuuu")