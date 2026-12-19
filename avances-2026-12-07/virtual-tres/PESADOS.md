# Una pared de tipo 2 con un extremo pesado

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Proposición.** En la notación de [DEFICIT](DEFICIT.md), supongamos `A>B` y `V>d`. Vale Stanley si se cumple al menos una de estas dos condiciones.

* Hay un punto mixto de L de peso al menos B.
* Hay un punto de tipo 0 en L de peso al menos `2B`. Su carga BB puede ser cero.

En conjunto con [TRES](TRES.md) y [DEFICIT](DEFICIT.md), la región que queda por tratar tiene `A>B`, `V>d`, todos los pesos mixtos menores que B y todos los pesos de tipo 0 menores que `2B`.

## Elección de la pared

Con `m≤2` ya vale [GENERAL](../virtual-extension/GENERAL.md). Tomá `m≥3`. Como `U+2V≤3d` y `V>d`, se tiene `U≤d−2`. Conservá todos los puntos de tipos 0, 1 y 3 y un punto de tipo 2. Si se usa la primera condición y el punto pesado es de tipo 2, elegilo como el que se conserva. Quitá los demás puntos de tipo 2 en orden creciente de carga p, de afuera hacia adentro. Quedan a lo sumo `W+U+1≤m−1` puntos mixtos en la base. Llamá h al punto mixto pesado en el primer caso y al punto de tipo 2 conservado en el segundo. Sean g su peso y b su carga.

Los rayos de cada punto quitado se ordenan como

```
A, A+B, A+B, p veces 2B, m−2−2p veces B, clase residual de L.
```

Al avanzar en la lista solo se pierden cortes. Por [CW″, §3](../../avances-2026-12-05/cubrimiento/RESULTADO.md), con los pivotes de la base en orden A, A, A y luego los m ordinarios, basta cubrir cada altura acumulada mediante un corte de rayos con exceso a lo sumo el peso de la primera clase de esa fila. Para las tres primeras alturas elegimos

| Altura | Corte | Exceso |
|---|---|---|
| A | A | 0 |
| 2A | 2A+B | B |
| 3A | 3A+2B | 2B |

Para `3A+jB`, con `1≤j≤m`, se alcanza el índice j o el siguiente. Por lo tanto en las filas ordinarias basta una primera clase de peso al menos B. El único ancho `2B` pedido corresponde a la **tercera fila de pivote A**.

## Un anfitrión mixto de peso al menos B

Construí la tabla por sufijos de [UNA, §2](UNA.md) con h primero por [GENERAL, §2](../virtual-extension/GENERAL.md), sin inflar la carga b. En las filas A donde se abre la marca poné B primero. En la tercera A la clase inicial pesa `g+B≥2B`. En las filas ordinarias el extremo pesa g o `g+B`, siempre al menos B. Esto vale incluso para `b=0`.

## Un punto de tipo 0 de peso al menos 2B

Podemos suponer `g<B`. Sea c el peso del punto de tipo 0 elegido y r su carga. Agrupá provisionalmente esa columna en h con carga

```
q=b+r ≤ ⌊(m−2)/2⌋ + ⌊m/2⌋ ≤ m−1,
```

pues h es de tipo 2. La tabla se obtiene sin la columna de c, con h como primera marca de carga q y las demás cargas sin cambios. En las primeras q filas ordinarias la marca está activa.

Restituí c **antes de h** en las tres filas A, antes de numerar las tres posiciones AA y asignar las fichas A en orden 1, 2, 1. Si c aloja una pareja AA puede recibir su ficha en una de las dos primeras filas. La construcción por sufijos de UNA sigue siendo válida. Las tres filas empiezan por una clase de peso al menos c. En particular la tercera empieza por `[c,g+B]`.

En las filas ordinarias desplegá el bloque así.

| Filas | Clases iniciales |
|---|---|
| Primeras r | `[c+B,g]` |
| Siguientes b | `[c,g+B]` |
| Restantes | `[c,g]` |

Los bordes del bloque y los cortes posteriores obedecen al entrelazado porque en todas las filas se restituyó la misma masa c. Si `r>0`, el primer corte nuevo `c+B` en la primera fila ordinaria tiene testigo en el final del bloque de la tercera A, con exceso `g<B`. Cuando se vuelve al corte c, el anterior `c+B` lo cubre con exceso B. Si `r=0`, el corte c ya estaba en la tercera A. Las demás transiciones repiten el corte interior. Así se cubren también los casos en que b o ambos parámetros son cero. Las primeras clases de las filas ordinarias pesan al menos c.

Quedan exactamente r parejas BB en la columna de c y b en la de g. Las demás cuotas no cambiaron. La [identidad de Tutte por pareja](../virtual-extension/APLICACION.md) da la serie requerida para la base virtual. En ambos casos queda al menos h en la recta, por lo cual el total exterior es un corte propio de cada pared. Con un solo punto de L en la base se usa la [convención de filas vacías](../virtual-extension/PELADO.md). El pegado por W1 concluye la prueba. ∎
