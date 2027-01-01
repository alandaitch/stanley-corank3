# Reconocimiento local de conjuntos generadores en rango arbitrario

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general de Stanley. Ningún humano revisó este texto.

## 1. Criterio

Sea $N$ una matroide finita de rango $r\ge2$ sobre $E$.
Un registro reparte un subconjunto $S\subseteq E$ en $r$ partes no vacías.
Reconoce a $A$ cuando $A\subseteq S$ y $A$ toca todas sus partes.
Se permite una lista con repeticiones de registros.

**Teorema candidato a mano.**
Suponga que para todo $A$ de tamaño a lo sumo $2r-1$ se cumple la regla siguiente.

- Si $A$ genera $N$, exactamente un registro reconoce a $A$.
- Si $A$ no genera $N$, ningún registro reconoce a $A$.

Entonces la regla vale para todos los subconjuntos.

En particular, para [Particiones con una caja por maximal](PARTICION_MAXIMA.md) bastan las ternas, cuaternas y quíntuplas.
Esto prueba el balance simbólico cuando se cumplen las pruebas locales.
La colocación de las cajas es otra condición.
El resultado en rango arbitrario solo trata del reconocimiento.

## 2. Prueba

Suponga que hay una infracción.
Elija una $A$ minimal por inclusión y ponga $m=|A|$.
Entonces $m\ge2r$ y todos sus subconjuntos propios cumplen la regla.

Si un registro reconoce a $A$, elija un elemento de $A$ en cada parte.
Los $r$ elementos forman una base por la regla local.
En consecuencia, ningún conjunto de rango menor que $r$ puede quedar reconocido.

Para cada registro que reconoce a $A$, llame esenciales a los elementos de $A$ cuya eliminación impide reconocerlo.
Son los elementos solos en su parte al restringirse a $A$.
Como $m>r$, hay a lo sumo $r-1$ esenciales.
Dos registros que reconocen a $A$ dejan algún elemento no esencial para ambos.
Al eliminarlo se conservarían ambos reconocimientos.
La minimalidad lo impide.

Resta el caso de un generador $A$ sin reconocimiento.
Sea $C$ el conjunto de colazos de la restricción a $A$.
Ponga $c=|C|$ y $B=A\setminus C$.
El conjunto $B$ es no vacío, pues $m>r$.
Para cada $x\in B$, un registro $R_x$ reconoce $A\setminus\{x\}$.
Su soporte omite a $x$, pues en otro caso reconocería a $A$.
Por tanto los $R_x$ son distintos.

En $A\setminus\{x\}$ hay a lo sumo $r-1$ esenciales para $R_x$, pues $m-1>r$.
Cada elemento de $C$ es esencial.
De lo contrario el registro reconocería un conjunto que no genera.

Para cada par distinto $x,y\in B$ se cumple al menos una de estas condiciones.

- $y$ es esencial para $R_x$ sobre $A\setminus\{x\}$.
- $x$ es esencial para $R_y$ sobre $A\setminus\{y\}$.

Si faltaran ambas condiciones, los registros reconocerían juntos $A\setminus\{x,y\}$.
Cuente los pares y obtenga
$$
 \binom{|B|}{2}\le |B|(r-1-c),\qquad m=|B|+c\le 2r-1-c.
$$
Esto contradice $m\ge2r$ y termina la prueba.

## 3. El límite de cinco en rango tres

En una lista arbitraria no basta comprobar hasta cuatro.
Use $U_{3,5}$ sobre los residuos módulo cinco.
Para cada $i$ tome las partes
$$
 \{i+1\},\qquad \{i+2\},\qquad \{i+3,i+4\}.
$$
Cada cuaterna se reconoce una vez, por su propio soporte.
Cada registro reconoce dos ternas.
No hay ternas repetidas.
En efecto, dos soportes distintos omiten $i$ y $j$.
Uno de esos índices es esencial en el registro del otro.
Luego las diez ternas se reconocen exactamente una vez.
Ningún registro reconoce el conjunto completo.

**Forma forzada del fallo.**
Si se comprobó hasta cuatro, cualquier infracción minimal tiene tamaño cinco por la prueba del §2.
En tal conjunto $A$ no caben dos reconocimientos.
En efecto, dos registros dejan al menos un elemento no esencial para ambos.
La cuenta del §2 da $c=0$ y exige igualdad en cada par.
Cada registro $R_i$ tiene sobre $A\setminus\{i\}$ dos esenciales y una parte doble.
Oriente $i\to j$ si $j$ es esencial para $R_i$.
Queda un torneo de cinco vértices con grado de salida dos en cada uno.

Este torneo es único salvo etiquetas.
Escoja un vértice cero y numere sus dos vecinos de salida como uno y dos, con $1\to2$.
Numere los vecinos de entrada como tres y cuatro, con $3\to4$.
El dos debe vencer a tres y cuatro.
El tres ya vence a cero y cuatro.
El cuatro debe vencer al uno.
Luego el uno vence al tres.
Son precisamente las flechas $i\to i+1,i+2$.
Las diez ternas reconocidas son por tanto bases.
La restricción es uniforme y los cinco registros se restringen al ejemplo indicado.
Ningún otro registro puede reconocer una terna en ese conjunto.

## 4. Control

El [programa](control_generadores_locales.py) produce el [registro](generadores_locales.log).
Los controles no intervienen en las pruebas.
Usamos Python 3.12 con aserciones activas.
Por cada matroide, enumeramos todos los registros posibles sin ordenar sus partes.
Eliminamos los que reconocen algún conjunto prohibido dentro del límite.
Recorrimos las listas por cobertura exacta de los conjuntos exigidos dentro del límite.
Esto no omite repeticiones admisibles.
Todo registro reconoce algún conjunto de tamaño igual al rango.
Finalmente comprobamos la regla sobre todos los subconjuntos, incluidos los de mayor tamaño.

| Matroides | Límite | Listas | Correctas en todos los tamaños |
|---|---:|---:|---:|
| 31 geometrías etiquetadas de cinco puntos | 4 | 2199 | 2175 |
| $U_{3,6}$ | 4 | 281574 | 255150 |
| 352 geometrías etiquetadas de seis puntos | 5 | 3435255 | 3435255 |
| $U_{2,6}$ | 3 | 945 | 945 |

En las dos primeras filas, todo fallo apareció ya en algún conjunto de cinco puntos.
