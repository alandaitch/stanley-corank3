# Segmento de cuarenta sitios sin vértices enteros

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Usamos los sistemas de [Isometría de las masas](ISOMETRIA_MASAS.md), §5.
Reemplazamos los órdenes completos por las [seis incidencias por sitio](INCIDENCIAS_ACTIVAS.md).
Para cada incidencia pedimos $m_b\ge d_i(p)$.
Conservamos las ecuaciones de masas de rectas, duraciones individuales y parejas.
No exigimos otras desigualdades.

**Resultado candidato asistido por cómputo.**
Hay un sistema de este tipo cuyo politopo es un segmento.
Su único punto entero es el punto medio.
Los dos vértices tienen coordenadas semienteras no enteras.
La obstrucción aparece en dos comparaciones con pendientes opuestas de valor absoluto dos.

El emparejamiento queda fijo en este enunciado.
El ejemplo permite rigidificar el punto medio cambiando parejas.
Además, el emparejamiento elegido no cumple la identidad matricial $VJ=K$.
Por tanto no resuelve la pregunta sobre sistemas válidos para pesos genéricos.

## 2. Datos del ejemplo

Use los puntos $0,\ldots,10$ y las cinco ternas
$$
 012,\quad034,\quad056,\quad135,\quad146.
$$
Cada cifra indica un punto.
Las ternas no repiten parejas.
Complete las parejas restantes con rectas ordinarias.
Tome los pesos
$$
 (4,4,4,4,4,4,4,4,1,6,4),\qquad n=43 .
$$
Hay 45 rectas.
La tabla cuenta las entradas y las duraciones que deben quedar sin emparejar.
Para las duraciones cuente los puntos con multiplicidad igual al número de rectas incidentes menos uno.

| Masa | 1 | 4 | 5 | 6 | 7 | 8 | 10 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Rectas | 0 | 0 | 9 | 0 | 1 | 21 | 9 | 5 |
| Duraciones | 9 | 66 | 0 | 9 | 0 | 0 | 0 | 0 |

Por tanto se piden $h=1+84-45=40$ sitios.
No hay coincidencias entre las dos listas.

Escriba $P_r(t)=(x_r,y_r,z_r)$ para el sitio de índice $r$.
Las coordenadas dependen afínmente de $t$ y suman $43$.
La última columna indica las pendientes de las dos primeras coordenadas.
La tercera es el opuesto de su suma.

| $r$ | $P_r(0)$ | $(x'_r,y'_r)$ |
|---:|---|---|
| 0 | $(8,11,24)$ | $(0,0)$ |
| 1 | $(8,23,12)$ | $(0,2)$ |
| 2 | $(8,31,4)$ | $(0,0)$ |
| 3 | $(10,27,6)$ | $(1,0)$ |
| 4 | $(12,11,20)$ | $(0,0)$ |
| 5 | $(14,13,16)$ | $(-1,1)$ |
| 6 | $(14,23,6)$ | $(1,0)$ |
| 7 | $(16,19,8)$ | $(0,0)$ |
| 8 | $(18,11,14)$ | $(-1,0)$ |
| 9 | $(18,15,10)$ | $(-1,0)$ |
| 10 | $(18,21,4)$ | $(1,-1)$ |
| 11 | $(20,17,6)$ | $(0,-1)$ |
| 12 | $(24,15,4)$ | $(0,0)$ |
| 13 | $(10,19,14)$ | $(-1,2)$ |
| 14 | $(14,17,12)$ | $(-1,1)$ |
| 15 | $(12,21,10)$ | $(0,1)$ |

Los otros 24 sitios son constantes.
$$
 \begin{aligned}
 P_{15+i}&=(4+4i,7,32-4i) && (1\le i\le7),\\
 P_{22+i}&=(4+4i,6,33-4i) && (1\le i\le8).
 \end{aligned}
$$
Para $r=31,\ldots,39$ tome $(4,y,39-y)$ con los siguientes valores de $y$, en ese orden.
$$
 4,\ 8,\ 12,\ 16,\ 20,\ 26,\ 30,\ 31,\ 35.
$$

## 3. Cámara y emparejamiento

Use la cámara estricta que contiene
$$
                   T_r=161P_r(0)+(r,r,-2r).
$$
Todas las sumas son iguales.
Se conservan las comparaciones estrictas originales y se deshacen todos los empates.
Así $P(0)$ pertenece a la clausura de esta cámara.

Calcule en $T$ los ausentes mínimos $b$ y los multigrados negativos $c(r,i)$.
Aquí $i$ recorre $x,y,z$, en ese orden.
Cada coordenada de un multigrado es cero o proviene de un sitio determinado.
Sustituya después las coordenadas de los sitios por variables.
Las formas resultantes son $m_b=n-|b|$ y $d_i(r)=n-|c(r,i)|$.

Evaluadas sobre $P(t)$, estas formas se agrupan por valor en cero y pendiente.
En cada grupo ordene las entradas lexicográficamente por el vector numérico $b$ calculado en $T$.
Ordene las duraciones lexicográficamente por $(r,i)$.
Empareje la primera con la primera, la segunda con la segunda y así sucesivamente.
Deténgase al agotar una lista.
En cada masa asigne libremente los puestos restantes a las etiquetas requeridas del §2.

**Cuenta asistida.**
Hay 81 entradas y 120 duraciones.
El [programa](control_vertices_de_incidencia.py) calcula ambos extremos de cada multigrado negativo según Incidencias, §2.
Comprueba los ausentes mínimos y vuelve a calcular las incidencias por comparación coordenada.
El [registro](vertices_de_incidencia.log) da los 15 grupos de valor y pendiente.
Se forman 36 parejas.
Los puestos restantes tienen pendiente cero y las multiplicidades del §2.
Así las ecuaciones se cumplen para todo $P(t)$.

Al fijar $n$ y eliminar cada $z_r$ quedan 80 incógnitas.
Las 45 ecuaciones de rectas, las 84 de duraciones y las 36 de parejas dan 165 filas.
El rango módulo 101 es 79 por eliminación.
El rango real es al menos ese y no puede ser mayor.
En efecto, la dirección de la tabla es no nula y anula las 165 filas.
Por tanto $P(t)$ describe todas las soluciones reales de las ecuaciones.

## 4. Las dos cotas

Para cada incidencia calcule la diferencia $m_b-d_i(r)$ en la recta de soluciones.
Esta tabla da las cuentas del programa.

| Pendiente | $-2$ | $-1$ | $0$ | $1$ | $2$ |
|---|---:|---:|---:|---:|---:|
| Incidencias | 5 | 26 | 179 | 29 | 1 |
| Mínimo en $t=0$ | 1 | 1 | 0 | 2 | 1 |

Se distinguen las dos cotas decisivas.
Los sitios $35,36$ son consecutivos en la última fila, con $y=20,26$.
Dos sitios móviles tienen coordenadas
$$
 P_1=(8,23+2t,12-2t),\qquad
 P_{13}=(10-t,19+2t,14-t).
$$
En las formas de la cámara fijada se tiene

| Duración | $c$ | $b$ incidente | $m_b-d$ |
|---|---|---|---|
| $d_z(35)=6$ | $(x_{35},y_{35},z_{36})$ | $(x_{35},y_{13},z_{36})$ | $y_{35}-y_{13}=1-2t$ |
| $d_y(36)=7-2t$ | $(x_{36},y_{13},z_{36})$ | $(x_{36},y_{13},z_1)$ | $z_{36}-z_1=1+2t$ |

Así la misma fila quieta limita dos movimientos de velocidad dos.
En el sitio $13$, la segunda coordenada compensa dos disminuciones unitarias.
En el sitio $1$, la tercera compensa un aumento doble de la segunda.
Las separaciones iniciales valen uno en ambas comparaciones.

La tabla de mínimos da exactamente
$$
                          -1/2\le t\le1/2 .
$$
Hay sitios enteros en $t=0$.
Por ejemplo $x_3=10+t$ obliga a $t$ entero para que todos los sitios sean enteros.
Así el punto medio es el único punto entero y los dos extremos son fraccionarios.
La cuenta directa de la unión de cajas en el punto medio da 9304 monomios.
El programa verifica además el numerador matroidal a partir de esos monomios.

## 5. Alcance y dependencia de los pesos

**Cambio de parejas.**
El registro contiene parejas de valor seis con pendientes $-1$ y $1$.
En cero se puede intercambiar una pareja de cada pendiente con la otra.
Las dos nuevas igualdades fuerzan $t=0$ sobre la recta anterior.
Por [Rigidificación](RIGIDIFICACION.md), §4, el núcleo nuevo es exactamente el anterior cortado por esa igualdad.
Así el sistema nuevo sí admite un vértice entero.

**Identidad que obstruye la variación genérica.**
Use $J,K,V$ de Isometría, §§4–5.
La siguiente cuenta fue propuesta durante la revisión independiente.
Con las parejas originales quedan libres la entrada
$$
                   m=n-x_{32}-y_{16}-z_{33}
$$
y las doce duraciones del lado derecho de
$$
 n+m=d_x(16)+\sum_{r=16}^{22}d_z(r)+d_x(31)+d_y(31)+d_z(31)+d_z(32).       \tag{1}
$$
Aquí «libres» significa sin emparejar.
La entrada tiene masa cinco y cada duración tiene masa cuatro.
El programa verifica sus puestos y la identidad de formas.

La identidad también se ve por telescopaje.
El primer término es $x_{16}-x_{32}$.
La suma siguiente da $z_{16}$.
Los cuatro términos finales dan $n-z_{33}$.
Así el lado derecho vale $2n-y_{16}-x_{32}-z_{33}$.

Si $VJ=K$, estas igualdades lineales admitirían cualquier variación de los pesos.
Esto se sigue de la eliminación de Isometría, §4, sin imponer desigualdades.
Varíe solo el peso del punto $8$ a velocidad uno.
Toda recta de masa cinco contiene ese punto.
Así el lado izquierdo de (1) tendría pendiente dos.
El lado derecho tendría pendiente cero, pues cada puesto corresponde a un punto de peso cuatro.
Es imposible para cualquier asignación de las etiquetas del mismo valor.

Este ejemplo descarta la integridad de algún vértice para un emparejamiento fijo arbitrario.
Queda abierta esa propiedad al imponer $VJ=K$.
