# Revisión adversarial: rectas de tres puntos

Fecha: 28 de noviembre de 2026.
Material: `avances-2026-11-28/rectas-de-tres/RESULTADO.md`, secciones 1 a 5 y 8.
Las rutas son relativas a esta carpeta. Los programas no importan código del autor.

## 1. Veredictos

| Resultado | Veredicto |
|---|---|
| Lema Z | Probado. |
| Hecho H2 | Probado. |
| Corolario Z1 | Probado. |
| Teorema B | Probado salvo detalles (observaciones 3 y 4). |
| Corolario B1 | Probado. Hipótesis ajustada (observación 6). |
| Corolario B2 | Probado. Hipótesis ajustada en la constante (observación 7). |
| Lema T | Probado. |
| Hecho H5, condición y caso cierto | Probado. |
| Lema G | Probado salvo detalles (observaciones 11 a 13). |
| Contraejemplo de R1 con rectas de 4 puntos | Confirmado. La pila con orden libre también. |

No encontré ningún enunciado falso.

## 2. Programas

| Archivo | Qué hace |
|---|---|
| `comun.py` | Espacio lineal, vector `h`, ideal `Γ`, cierre, pureza, conteo, anidamiento y buscador de órdenes de bloques. |
| `control_buscador.py` | Compara el buscador con fuerza bruta sobre todas las permutaciones. |
| `teo_b.py` | Receta de la prueba del Teorema B, caso por caso. Controla (H), anidamiento e ideal. |
| `cotas.py`, `cotas_b2.py` | Prueban si las hipótesis de B, B1 y B2 son ajustadas. |
| `lema_t.py` | Construcción del Lema T en transiciones aisladas. |
| `lema_g.py` | Enumera todas las PVE con espesores dados. Compara con la pila real. |
| `cuatro.py` | Contraejemplo de R1 con rectas de 4 puntos y pila con orden libre. |

El vector `h` sale de `T_N(1,x) = (x−1)^(−3) Σ_S Π_(p∈S) (x^(a_p) − 1)`.
La suma recorre los conjuntos `S` de puntos de rango 3. Hasta 11 puntos recorro todos los `S`.
Con más puntos uso el complemento: los conjuntos de rango 2 o menos. Las dos fórmulas coinciden en Fano.
El numerador de `Γ` de una PVE lo deduje de nuevo por franjas. Coincide con el de la ecuación (N).

Registros: `*.log` y `*.json` de esta carpeta.

## 3. Cómputo

**Buscador.** 3.000 instancias de 5 a 7 puntos. Coincide con fuerza bruta en 2.919 positivos y 81 negativos.

**Teorema B (`teo_b.py`, semillas 1 a 3).** 120.000 instancias. Familias: B1, B2, rectas de 3 puntos, rectas de 3 a 5 puntos, Fano, AG(2,3) y STS(13).
Pesos: unitarios, uniformes, geométricos, dos pesados y casi iguales. Primer centro y desempates al azar.

| Dato | Cantidad |
|---|---:|
| Órdenes R1 con (H) | 87.116 |
| De ellos con rectas de 4 o 5 puntos | 2.856 |
| Receta anidada | 87.116 |
| Ideales verificados contra `h` | 15.905 |
| Órdenes de B1 o B2 sin (H) | 0 |
| Fallas | 0 |

La receta elige al azar entre las opciones que la prueba permite. Ninguna elección falló.

**Lema T (`lema_t.py`).** 48.891 transiciones al azar. Todas anidan.

**Contraejemplo de R1 (`cuatro.py`).** Rectas `{1,2,8,9}`, `{3,6,7,9}`, `{4,5,7,8}`.
Con los pesos reducidos `(18,15,11,12,16,17,14,13,10,19)`, ningún primer centro tiene pila R1.
Con los pesos originales de masa 11.477 pasa lo mismo.
Los pesos son distintos. Entonces R1 no tiene desempates.
La pila con orden libre del registro del autor es válida. Controlé centros, bloques reales, anidamiento e ideal.
`|Γ| = 328.981 = Σ h_i`. Cierre, pureza y conteo dieron bien.

## 4. Observaciones

1. **Lema Z.** La prueba usa `j ≥ 1` sin decirlo. Vale porque `u_0 = 0 < l'`. Detalle de redacción.

2. **Pesado.** "Zona no vacía si y solo si pesado" vale. La zona cae dentro de `[1, W' − 1]`. Lo comprobé a mano.

3. **Teorema B, (F2).** La prueba escribe solo el caso `q ∉ P`. El caso `q ∈ P` también vale: `a(P) ≥ τ + 2 > a_q`. Entonces `P ≠ {q}`. Detalle de redacción.

4. **Teorema B, alcance.** "Vale para cualquier espacio lineal y cualquier primer centro" exige (H) para el orden elegido.
   (H) depende del desempate de R1. El enunciado debe decir "para un orden R1 que cumple (H)".
   Revisé los casos borde: piso superior final, `q` dentro de un bloque pesado, dos puntas activas, piso con dos bloques. Todos están cubiertos.

5. **Condición 2 de (H).** No se puede quitar. Testigo con una recta de 5 puntos:
   7 puntos, recta `{0,1,3,5,6}`, pesos `(11,13,13,11,13,12,12)`, primer centro 1.
   Los dos órdenes R1 cumplen la condición 1 y violan la condición 2. Ninguno tiene órdenes anidados (fuerza bruta).
   En `cotas.py` encontré 830 órdenes de este tipo sin pila entre 5.385.

6. **Corolario B1 es ajustado.** Con tres rectas de 3 puntos por punto, falla "todo primer centro".
   Testigo: Fano con pesos `(202,219,245,239,237,247,225)` y las rectas de `nucleo.fano()`.
   Los primeros centros 1 y 4 no tienen pila R1. Los otros cinco sí. Coincide con el autor.

7. **Corolario B2 es ajustado en la constante.** Con `b_(i+2) + b_(i+3) ≤ b_i + 2` falla la conclusión.
   Testigo: Fano con rectas `013, 124, 235, 346, 450, 561, 602` y pesos `(3,2,3,4,4,3,5)`. Primer centro 5.
   Los demás pesos son `5,4,4,3,3,2`. La condición falla solo en `i = 1`: `4 + 3 = 7 > 5 + 1`.
   Ninguno de los cuatro órdenes R1 tiene órdenes anidados (fuerza bruta). Los otros primeros centros sí tienen pila.
   `cotas_b2.py`: holgura 1, 0 fallas en 3.000; holgura 2, 4 fallas; holgura 3, 1; holgura 10, 1.
   Las fallas son de la conclusión de B2, no de T3: otro primer centro siempre sirvió.

8. **Condición 1 de (H) con rectas de 3 puntos.** No encontré un orden R1 sin pila. Revisé 664 órdenes que violan la condición 1.
   Esto concuerda con T3. La condición 1 es una hipótesis de la técnica, no de la conclusión.

9. **Lema T.** Revisé la regla de cubrimiento, los cuatro casos del prefijo y la excepción de los ciclos.
   Los bloques inferiores son intervalos del orden de puntos. Entonces cada `T` elegido es un prefijo. La prueba es correcta.

10. **Hecho H5.** La desigualdad `|ε(T) − ε(S) − ε_q| < w` vale porque cada punto aparece una sola vez. El caso cierto también es correcto.

11. **Lema G: hipótesis que usa de verdad.** Los Pasos 3 y 4 usan solo sumas de subconjuntos distintas.
    El Paso 2 usa multiconjuntos. El Paso 1 arma multiconjuntos que pueden repetir puntos.
    Hipótesis suficiente que la prueba usa: (U1) subconjuntos distintos tienen masas distintas; (U2) cada `Q_(s+1)` es el único multiconjunto de masa `W_s`.
    (U) implica (U1) y (U2). La prueba escrita no funciona con (U1) sola.

12. **Lema G: detalle del Paso 3.** Falta el caso `A ⊆ L`. Ahí ningún punto de `A` se borra y `ent(A) = 0`. La cuenta sigue valiendo.
    El ejemplo de (U) es correcto. También sirve `B = m + 1`: lo comprobé para `m = 4`.

13. **Lema G: cómputo.** Con pesos que cumplen (U), la masa mínima es grande. Con 4 puntos supera 400. El enumerador exacto no llega.
    Probé dos variantes chicas con todas las rectas `L` y todos los órdenes:
    - Sin hipótesis (pesos 1 a 4, masa ≤ 24): 4.185 PVE no reales que anidan. Las 4.185 pasaron el control contra `h`. La hipótesis es necesaria.
    - Con (U1) sola (4 puntos, masa ≤ 36): 1.855 casos, 0 PVE no reales.
    - Con (U1) sola y 5 puntos (masa ≤ 64): la corrida no terminó en 40 minutos. La detuve. Sin dato.
    Conjetura del revisor: (U1) alcanza. Falta una prueba del Paso 2 sin multiconjuntos.

14. **Contraejemplo de R1: registros del autor.** `falla_cuatro.json` marca "limite" para el programa 2 con los pesos reducidos.
    El registro `falla_cuatro_programa2.json` da "no" para cada primer centro. Mi programa confirma el "no" en los dos vectores.

## 5. Correcciones aplicadas al texto revisado

El coordinador pidió aplicar los detalles en `avances-2026-11-28/rectas-de-tres/RESULTADO.md`.
Cada cambio lleva la marca "Corrección de la revisión".

1. Teorema B: el enunciado pide (H) para el orden R1 elegido (observación 4).
2. Teorema B, (F2): agregué el caso `q ∈ P` (observación 3).
3. Corolarios B1 y B2: agregué la nota de hipótesis ajustadas con los dos testigos (observaciones 6 y 7).
4. Lema G: agregué (U1) y (U2). El enunciado ahora pide (U1) y (U2). (U) queda como condición suficiente (observación 11).
5. Lema G, Paso 2: cita (U2). Paso 3: cita (U1) y trata el caso `A ⊆ L` (observación 12).

No cambié otras partes del archivo.

## 6. Reproducción

```
python3 control_buscador.py
python3 teo_b.py 40000 1          # semillas 1, 2 y 3
python3 lema_t.py 50000 1
python3 cotas.py 20000 3
python3 cotas_b2.py 3000 2
NMAX=24 python3 lema_g.py chico 300 2
NMAX=36 MSD=4 python3 lema_g.py sd 400 2
NMAX=64 MSD=5 python3 lema_g.py sd 12 3   # no terminó en 40 minutos
python3 cuatro.py
```
