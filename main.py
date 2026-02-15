import random
from clases.jugador import Jugador
from clases.enemigo import Enemigo


def main():
    nombre_jugador = input(
        "¡Bienvenido a la aventura en el Espacio! Por favor, ingresa tu nombre:"
    )
    jugador = Jugador(nombre_jugador)

    enemigos = [
        Enemigo("Alien", 50, 10),
        Enemigo("Robot", 30, 5),
        Enemigo("Zombie", 70, 15),
    ]

    enemigos_derrotados = []

    print("Comienza el juego...")

    while enemigos:
        enemigo_actual = random.choice(enemigos)
        if enemigo_actual in enemigos_derrotados:
            continue

        print(f"Te ecnontraste con un {enemigo_actual.nombre}en tu camino")

        while enemigo_actual.salud > 0:
            accion = input("¿Qué deseas hacer? (atacar/huir): ").lower()

            if accion == "atacar":
                dano_jugador = jugador.atacar()
                print(
                    f"Has atacado a {enemigo_actual.nombre} y le has causado {dano_jugador} puntos de daño."
                )
                enemigo_actual.recibir_dano(dano_jugador)

                if enemigo_actual.salud > 0:
                    dano_enemigo = enemigo_actual.atacar()
                    print(
                        f"{enemigo_actual.nombre} te atacó y te causó {dano_enemigo} punto de daño"
                    )
                    jugador.recibr_dano(dano_enemigo)

            elif accion == "huir":
                print("Has decidido huir del combate")
                break

        if jugador.salud <= 0:
            print("Has sido derrotado. Fin del juego.")
            break

        if enemigo_actual.salud <= 0:
            enemigos_derrotados.append(enemigo_actual)
            enemigos.remove(enemigo_actual)

        jugador.ganar_experiencia(20)

        continuar = input("¿Deseas continuar? (s/n): ").lower()

        if continuar != "s":
            print("gracias por jugar")
            break

    if not enemigos:
        print("¡Felicidades! Has derrotado a todos los enemigos.")


if (
    __name__ == "__main__"
):  # nos asegura que el codigo se ejecute solo si el archivo es ejecutado como script principal
    main()
