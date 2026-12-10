# Comprobaciones visibles de M3

## Parte 1 · El juego

Prueba las funciones de lógica antes de abrir la interfaz gráfica (el bloque final de
`logic_student.py` es un buen punto de partida):

- `descubre_carta` devuelve `False` para una posición fuera del tablero, para una carta
  ya visible o encontrada y cuando ya hay dos cartas pendientes;
  - **Comprobado:** devuelve `False` sin modificar el estado ante coordenadas fuera de rango (ej. `(9, 9)` o índices negativos), cartas ya en `VISIBLE` o `ENCONTRADA`, y cuando `len(partida["pendientes"]) == 2`.
- nunca hay más de dos cartas en `"pendientes"`;
  - **Comprobado:** `descubre_carta` bloquea cualquier nuevo descubrimiento en cuanto `"pendientes"` tiene 2 posiciones.
- `resuelve_turno` deja una pareja en `ENCONTRADA` y vuelve a ocultar dos símbolos
  distintos; en ambos casos suma un movimiento y vacía `"pendientes"`;
  - **Comprobado:** si los símbolos coinciden pasan a `ENCONTRADA`, `"parejas"` suma `1` y devuelve `True`; si difieren vuelven a `OCULTA` y devuelve `False`. En ambos casos `"movimientos"` suma `1` y `"pendientes"` queda como `[]`.
- `resuelve_turno` lanza `ValueError` si no hay exactamente dos cartas pendientes.
  - **Comprobado:** probado llamando a `resuelve_turno` con `0` y `1` carta pendiente; lanza `ValueError` en ambos casos.

Después juega partidas de 2×4, 2×6 y 4×4 para comprobar la integración con el motor.
- **Comprobado:** jugadas partidas completas en `2×4`, `2×6` y `4×4` con `game.py`, verificando el retardo de 900 ms al voltear dos cartas, los contadores y la victoria mediante `ha_ganado`.

## Parte 2 · Las estadísticas

Escribe en `memory_stats_test.py` una función de prueba por ejercicio y comprueba que
`python memory_stats_test.py` imprime los «Resultados esperados» del README. Además:
- **Comprobado:** ejecutado `python memory_stats_test.py` leyendo `./data/partidas.csv` (73 partidas) con salida idéntica a la del `README.md`.

- `ranking(partidas, "FACIL", 5)` ordena bien los empates: a igualdad de movimientos, menos
  segundos; a igualdad de segundos, la partida más antigua;
  - **Comprobado:** al ordenar por `(movimientos, segundos, fecha)`, en el empate a 7 movimientos y 44 segundos sale primero `Félix Marín` (`2026-09-30 16:50`) antes que `Gala Ortiz` (`2026-11-03 20:15`).
- `ranking([])` y `partidas_por_mes([])` devuelven una lista y un diccionario vacíos;
  - **Comprobado:** ante una lista vacía `[]`, `ranking([])` devuelve `[]` y `partidas_por_mes([])` devuelve `{}` (verificado en `test_casos_limite`).
- `jugador_con_mas_victorias` resuelve un empate por orden alfabético: los datos de ejemplo
  no traen ninguno, así que pruébalo con una lista pequeña de `Partida` hecha a mano;
  - **Comprobado:** probado en `test_casos_limite` con una lista manual de cuatro partidas terminadas de `"Zoe"` y `"Ana"` (2 victorias cada una); por orden alfabético devuelve `("Ana", 2)`.
- en `mejor_tiempo_por_tablero`, la partida más rápida del tablero 6×6 no está terminada y
  no debe salir;
  - **Comprobado:** filtrando con `esta_terminada`, se ignoran las partidas inacabadas más rápidas del `6×6` (`52` s, `85` s y `102` s) y devuelve `Aitana Rey` con `151` segundos.
- al completar una partida en el juego, la tuya aparece en `data/mis_partidas.csv` y, si
  es de las mejores de su dificultad, en la clasificación.
  - **Comprobado:** al completar una partida en `game.py`, el motor la guarda en `data/mis_partidas.csv` y actualiza la clasificación en pantalla usando `lee_partidas` y `ranking`.
