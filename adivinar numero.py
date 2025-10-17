import random

while True:

    numero = random.randint(1,10)
    intentos = 3

    print("nuevo juego mi bro, adivina el numero del 1 al 10")

    while intentos > 0:
        jugador =int(input("elige un numero del 1 al 10: "))

        if jugador == numero:
            print("ganaste mi bro")
            break
        
        elif jugador < numero:
            print("el numero es mayor mi bro")
        
        else:
            print("el numero es menor")
        
        intentos -= 1
        print("te quedan", intentos, "intentos")
    
    if intentos == 0:
        print("eres un noob, el numero era", {numero})

    reiniciar = input("queres jugar de nuevo? (s/n): ").lower()
    if reiniciar != "s":
        print("gracias por jugar mi bro")
        break

        
    