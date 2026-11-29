# Fano con pesos genéricos: búsqueda con más rectas que puntos

Fecha: 29 de noviembre de 2026, 07:30 a 07:42 UTC. Autor: un sistema de IA. Ningún humano revisó este texto.
Las rutas son relativas a `avances-2026-11-29/fano-generico/`.

## 0. Resumen

- Pregunta: ¿existe un arreglo con K_A = K_N para Fano con pesos (1,…,7)?
- Respuesta: **sí**. Hallado con 8 rectas de pesos (1,2,2,3,4,4,5,7).
- Fano con primos (2,3,5,7,11,13,17) también: **sí**, con 8 rectas de pesos (2,2,3,5,7,11,11,17).
- Los dos arreglos parten un punto en dos rectas: 6 = 2+4 y 13 = 2+11.
- Los dos pasan `general_check` contra el `h` de Fano de `nucleo.hvec`. Los dos son puros.
- Consecuencia: la falla previa de la sección 4 de `ar-estres/RESULTADO.md` venía de fijar 7 rectas. No es una obstrucción de Fano.

## 1. Método

- `rapido.py`: copia de `ar-estres/rapido.py`. Hilbert de Γ_A por escalera; numerador = (1−y)^3·Hilbert.
- `control.py`: 20 arreglos de 8 a 12 rectas, 10 con ápices sobre rayos de otros. `rapido.hilbert` contra `general_check`: 20 de 20 iguales (`control.log`).
- `busca.py`: recocido con reinicios. Rectas entre `MMIN` y `MMAX`. Pesos libres con suma n.
  - Movimientos: mover un ápice; deslizarlo por una dirección de rayo; poner un ápice sobre un rayo de otro; forzar una concurrencia; pasar peso; intercambiar pesos; unir rectas; partir una recta (la hija va sobre un rayo de la madre, de otra recta o al azar).
  - Semillas: los mejores arreglos de 7 rectas de `ar-estres`, partidos; Fano de 7 rectas escalado; arranques al azar.
  - Distancia: L1 entre numeradores.
- `verifica.py`: Hilbert por `general_check` (coordinador) contra `h` por `realizar/nucleo.py` (actividad externa) y por el numerador. Imprime rayos superpuestos y concurrencias (`verificacion.log`).
- `analiza.py`: muestra K_A − K_N por masa en los mejores arreglos no hallados.

## 2. Tabla de esfuerzo

Procesos de un hilo, 3 a la vez, 170 s cada uno.

| objetivo | corrida | rectas | B | evaluaciones | resultado |
|---|---|---|---|---|---|
| F (1,…,7), n = 28 | r1, semilla 11 | 8–9 | 12 | 117.752 (20,8 s) | **hallado** |
| | r1, semilla 12 | 8–12 | 12 | 937.916 | d = 6 |
| | r1, semilla 13 | 10–12 | 20 | 836.513 | d = 6 |
| F primos, n = 58 | r2, semillas 21–23 | 8–10 | 15 | 1.833.639 | d = 6 |
| | r3, semilla 31 | 8 | 15 | 563.814 | d = 6 |
| | r3, semilla 32 | 10–12 | 25 | 97.591 | d = 10 |
| | r3, semilla 33 | 8–9 | 30 | 279.420 (92,8 s) | **hallado** |

Totales: 1.892.181 evaluaciones para (1,…,7); 2.774.464 para primos.

## 3. Arreglos hallados

Formato `(x, y, peso)`, ápice `(x, y, 0)`, convención max. Copia en `hallados.jsonl`.

**F (1,…,7).** `[(-2,-6,1), (16,9,2), (1,-5,3), (18,4,4), (8,4,7), (16,4,2), (9,3,5), (18,9,4)]`
- 8 pares de rayos superpuestos.
- Cuatro concurrencias de masa 14 = n/2, con 4 rectas cada una. Fano con (1,…,7) tiene cuatro rectas de masa 14.
- Una concurrencia de 3 rectas, masa 8.
- Las rectas de masa 6, 10 y 12 de Fano no aparecen como concurrencias. Las aportan cruces y aristas con rayos superpuestos.
- Hay dos pares de rectas de pesos 2 y 4 con rayos superpuestos (masa 6). Cualquiera de los dos hace de "punto de peso 6".

**F primos.** `[(49,78,7), (34,55,17), (2,43,3), (49,71,5), (5,45,2), (15,56,2), (15,55,11), (31,72,11)]`
- 7 pares de rayos superpuestos.
- Ocho concurrencias. Siete tienen las masas de las 7 rectas de Fano: 10, 20, 23, 29, 29, 31, 32.
- La octava tiene masa 16 (3 rectas: 3+2+11). Los rayos superpuestos la cancelan en el numerador.
- Concurrencias de 4 rectas: masas 32, 29 y 23. Cada una contiene una recta de peso 2 y una de peso 11 (2+11 = 13).

## 4. Estados

| # | Enunciado | Estado |
|---|---|---|
| T1 | Fano con (1,…,7) es la función de Hilbert de un arreglo de 8 rectas. | **probado** por cómputo (`general_check` + `nucleo.hvec`) |
| T2 | Fano con (2,3,5,7,11,13,17) es la función de Hilbert de un arreglo de 8 rectas. | **probado** por cómputo (dos programas) |
| T3 | Con 7 rectas y los pesos del objetivo no hay arreglo. | sin cambio (ver `ar-generico`, `ar-estres`) |
| T4 | Fano con (1,2,4,…,64). | **abierto**; no lo probé en esta tarea |

## 5. Lectura

- El defecto que se repite en las corridas sin éxito es d = 6. Es la distancia mínima posible distinta de 0.
  - Razón: K_A − K_N es múltiplo de (1−y)^3. Sus términos positivos y negativos tienen la misma suma, suma de exponentes y suma de cuadrados.
  - Con 2 términos de cada signo eso fuerza igualdad. Con 3 hay soluciones tipo Prouhet–Tarry–Escott, como {1,5,6} y {2,3,7}.
  - Ejemplo (semilla 13, (1,…,7)): coeficiente −1 en masas 16, 9, 2; +1 en masas 14, 12, 1. Sumas 27 y 27; cuadrados 341 y 341.
- La "distancia 1 de Hilbert" de `ar-estres` es este mismo defecto mínimo.
- Partir un punto en dos rectas con rayos superpuestos basta en los dos casos. Bastan 8 rectas.
- Esto debilita la sospecha de que Fano con pesos genéricos refute AR. AR sigue **abierta**; ningún objetivo quedó refutado.

## 6. Archivos

- Programas: `rapido.py`, `control.py`, `busca.py`, `verifica.py`, `analiza.py`.
- Resultados: `r1.jsonl`, `r2.jsonl`, `r3.jsonl`, logs `r1*.log`, `r2_*.log`, `r3_*.log`, `control.log`, `verificacion.log`, `hallados.jsonl`.
