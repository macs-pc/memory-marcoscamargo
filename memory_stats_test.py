from memory_stats import *


def test_lee_partidas(ruta: str) -> None:
    print("TEST lee_partidas")
    partidas = lee_partidas(ruta)
    print(f"Número de partidas leídas: {len(partidas)}")
    print()
    print("Las dos primeras partidas son:")
    for partida in partidas[:2]:
        print(partida)
    print()
    print("Las dos últimas partidas son:")
    for partida in partidas[-2:]:
        print(partida)


def test_ranking(partidas: list, dificultad: Optional[str], n: int) -> None:
    print("TEST ranking")
    print(f"Las {n} mejores partidas de dificultad {dificultad} son:")
    for jugador, movimientos, segundos in ranking(partidas, dificultad, n):
        print(f"{jugador} con {movimientos} movimientos en {segundos} segundos.")


def test_jugador_con_mas_victorias(partidas: list) -> None:
    print("TEST jugador_con_mas_victorias")
    jugador, victorias = jugador_con_mas_victorias(partidas)
    print(f"El jugador con más victorias es {jugador} con {victorias} partidas terminadas.")


def test_mejor_tiempo_por_tablero(partidas: list) -> None:
    print("TEST mejor_tiempo_por_tablero")
    mejores = mejor_tiempo_por_tablero(partidas)
    for tablero in sorted(mejores):
        jugador, segundos = mejores[tablero]
        print(f"En el tablero {tablero.filas}x{tablero.columnas} el mejor tiempo es de "
              f"{jugador} con {segundos} segundos.")


def test_partidas_por_mes(partidas: list, jugador: Optional[str]) -> None:
    print("TEST partidas_por_mes")
    print(f"Las partidas por mes del jugador {jugador} son:")
    por_mes = partidas_por_mes(partidas, jugador)
    for mes in sorted(por_mes):
        print(f"{mes}: {por_mes[mes]}")


def test_casos_limite(partidas: list) -> None:
    print("TEST casos límite")
    print(ranking([]) == [], partidas_por_mes([]) == {})

    def hecha(jugador: str, segundos: int) -> Partida:
        return Partida("X", jugador, datetime(2026, 9, 1), Tablero(2, 2), 3, 2, segundos, "FACIL")

    empate = [hecha("Zoe", 10), hecha("Ana", 10), hecha("Zoe", 20), hecha("Ana", 20)]
    print(jugador_con_mas_victorias(empate) == ("Ana", 2))
    print(jugador_con_mas_victorias([]) == (None, 0))
    print(Tablero(6, 6) in mejor_tiempo_por_tablero(partidas))


if __name__ == "__main__":
    partidas = lee_partidas("./data/partidas.csv")
    test_lee_partidas("./data/partidas.csv")
    print()
    test_ranking(partidas, None, 3)
    print()
    test_ranking(partidas, "DIFICIL", 3)
    print()
    test_ranking(partidas, "FACIL", 5)
    print()
    test_jugador_con_mas_victorias(partidas)
    print()
    test_jugador_con_mas_victorias([])
    print()
    test_mejor_tiempo_por_tablero(partidas)
    print()
    test_partidas_por_mes(partidas, None)
    print()
    test_partidas_por_mes(partidas, "Bruno Salas")
    print()
    test_partidas_por_mes(partidas, "Nadie")
    print()
    test_casos_limite(partidas)
