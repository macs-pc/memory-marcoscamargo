"""Hito M3 — Memory. Estadísticas de las partidas.

Completa las cinco funciones. Este módulo tiene el mismo formato que el examen práctico y
que el Control 2 (que usa datos muy parecidos a éstos, pero no idénticos): un CSV, dos
NamedTuple obligatorias y funciones que leen, filtran, agregan y ordenan esos datos.
NO cambies los nombres de las funciones, sus parámetros ni
los campos de las NamedTuple: el motor usa `lee_partidas` y `ranking` para pintar la
clasificación al terminar una partida.

Puedes añadir todas las funciones auxiliares que quieras. Escribe sus pruebas en
memory_stats_test.py y ejecuta ese módulo para probarlas.
"""

import csv
from datetime import datetime
from typing import NamedTuple, Optional

Tablero = NamedTuple("Tablero", [
    ("filas", int),
    ("columnas", int),
])

Partida = NamedTuple("Partida", [
    ("id_partida", str),
    ("jugador", str),
    ("fecha", datetime),
    ("tablero", Tablero),
    ("movimientos", int),
    ("parejas", int),
    ("segundos", int),
    ("dificultad", str),
])


def esta_terminada(partida: Partida) -> bool:
    """Devuelve True si la partida tiene todas las parejas de su tablero."""
    total_parejas = partida.tablero.filas * partida.tablero.columnas // 2
    return partida.parejas == total_parejas


def lee_partidas(ruta: str) -> list:
    """Ejercicio 1."""
    partidas = []
    with open(ruta, encoding="utf-8", newline="") as fichero:
        lector = csv.reader(fichero)
        next(lector, None)
        for fila in lector:
            if not fila:
                continue
            (
                id_partida,
                jugador,
                fecha_str,
                filas_str,
                columnas_str,
                movimientos_str,
                parejas_str,
                segundos_str,
                dificultad,
            ) = fila
            fecha = datetime.strptime(fecha_str, "%Y-%m-%d %H:%M")
            tablero = Tablero(int(filas_str), int(columnas_str))
            partida = Partida(
                id_partida,
                jugador,
                fecha,
                tablero,
                int(movimientos_str),
                int(parejas_str),
                int(segundos_str),
                dificultad,
            )
            partidas.append(partida)
    return partidas


def ranking(partidas: list, dificultad: Optional[str] = None, n: int = 3) -> list:
    """Ejercicio 2."""
    filtradas = []
    for partida in partidas:
        if esta_terminada(partida) and (dificultad is None or partida.dificultad == dificultad):
            filtradas.append(partida)

    ordenadas = sorted(filtradas, key=lambda p: (p.movimientos, p.segundos, p.fecha))
    resultado = []
    for partida in ordenadas[:max(0, n)]:
        resultado.append((partida.jugador, partida.movimientos, partida.segundos))
    return resultado


def jugador_con_mas_victorias(partidas: list) -> tuple:
    """Ejercicio 3."""
    victorias_por_jugador = {}
    for partida in partidas:
        if esta_terminada(partida):
            victorias_por_jugador[partida.jugador] = (
                victorias_por_jugador.get(partida.jugador, 0) + 1
            )

    if not victorias_por_jugador:
        return (None, 0)

    mejor = sorted(victorias_por_jugador.items(), key=lambda par: (-par[1], par[0]))[0]
    return (mejor[0], mejor[1])


def mejor_tiempo_por_tablero(partidas: list) -> dict:
    """Ejercicio 4."""
    mejor_por_tablero = {}
    for partida in partidas:
        if esta_terminada(partida):
            actual = mejor_por_tablero.get(partida.tablero)
            if actual is None or (partida.segundos, partida.fecha) < (
                actual.segundos,
                actual.fecha,
            ):
                mejor_por_tablero[partida.tablero] = partida

    resultado = {}
    for tablero in sorted(mejor_por_tablero):
        partida = mejor_por_tablero[tablero]
        resultado[tablero] = (partida.jugador, partida.segundos)
    return resultado


def partidas_por_mes(partidas: list, jugador: Optional[str] = None) -> dict:
    """Ejercicio 5."""
    conteo = {}
    for partida in partidas:
        if jugador is None or partida.jugador == jugador:
            mes = partida.fecha.strftime("%Y-%m")
            conteo[mes] = conteo.get(mes, 0) + 1

    resultado = {}
    for mes in sorted(conteo):
        resultado[mes] = conteo[mes]
    return resultado
