import random

OPCIONES = ["piedra", "papel", "tijera"]
ultima = None

def jugada_maquina():
    global ultima
    disponibles = [x for x in OPCIONES if x != ultima]
    if disponibles:
        eleccion = random.choice(disponibles)
        ultima = eleccion
        return eleccion
    return random.choice(OPCIONES)

def jugar_ronda(eleccion_jugador, eleccion_rival):
    """
    Devuelve 'jugador', 'rival' o 'empate' según quién gana la ronda.
    """

    if eleccion_jugador == eleccion_rival:
        return "empate"

    gana_jugador = {
        "piedra": "tijera",
        "papel": "piedra",
        "tijera": "papel"
    }

    if gana_jugador[eleccion_jugador] == eleccion_rival:
        return "jugador"

    return "rival"


# ---------- Prueba en consola ----------
if __name__ == "__main__":

    victorias_jugador = 0
    victorias_rival = 0
    victorias_necesarias = 3

    while victorias_jugador < victorias_necesarias and victorias_rival < victorias_necesarias:

        eleccion_pc = jugada_maquina()
        eleccion_jugador = input("Elige piedra, papel o tijera: ").lower()

        if eleccion_jugador not in OPCIONES:
            print("Opción inválida. Intenta de nuevo.")
            continue
        resultado = jugar_ronda(eleccion_jugador, eleccion_pc)

        print(f"\nTú: {eleccion_jugador}")
        print(f"Computadora: {eleccion_pc}")

        if resultado == "empate":
            print("🤝 ¡Empate! Se repite la ronda.\n")
            continue

        elif resultado == "jugador":
            victorias_jugador += 1
            print("🎉 ¡Ganaste esta ronda!\n")

        else:
            victorias_rival += 1
            print("💻 Ganó la computadora.\n")

    print("========== RESULTADO FINAL ==========")
    print(f"Tú: {victorias_jugador}  |  Computadora: {victorias_rival}")

    if victorias_jugador > victorias_rival:
        print("🏆 ¡Ganaste el juego!")
    else:
        print("🏆 Ganó la computadora el juego.")