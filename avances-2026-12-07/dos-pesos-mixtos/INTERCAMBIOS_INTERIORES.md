# Intercambios interiores y direcciones que permanecen libres

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance

Usá [Isometría de las masas](ISOMETRIA_MASAS.md) y [Rigidificación](RIGIDIFICACION.md).
Llamá dimensión libre a la dimensión de $\ker(1-C)$.
Es la dimensión de las soluciones de las igualdades con datos fijos, sin imponer desigualdades.
Una cámara significa tres órdenes estrictos realizables de los sitios.
Para los empates usá una cámara cuya clausura contiene los sitios.

**Criterio candidato a mano.**
Fijá una configuración y las formas de una cámara.
Se puede calcular la menor dimensión libre.
Basta imponer simultáneamente todas las igualdades entre entradas y duraciones de igual valor.
El §2 precisa la afirmación incluyendo los datos fijos.
La dimensión resultante se alcanza mediante intercambios de parejas en esa configuración.

**Ejemplo candidato asistido por cómputo.**
Usá el politopo de [Incidencias activas](INCIDENCIAS_ACTIVAS.md).
Hay un sistema cuyo politopo es un segmento con exactamente dos puntos enteros.
Ambos son interiores al segmento.
En ninguno se alcanza dimensión libre cero por intercambios.
Esto vale incluso al elegir otra cámara cuya clausura contenga ese punto.

Tampoco sirven recorridos finitos con estas reglas.

- Partí del sistema indicado y de cualquiera de sus puntos enteros.
- Desplazá continuamente los sitios dentro del sistema actual.
  Los sitios pueden tener coordenadas reales.
- Cambiá de cámara o de parejas solo en puntos enteros.
  No aumentes la dimensión libre.
  Conservá los sitios rotulados y los datos matroidales.
  Admití también sistemas de incidencias cuyas formas sirven allí por clausura.

No se excluyen recorridos con aumentos de dimensión o cambios en puntos fraccionarios.
No se afirma la identidad matricial $VJ=K$ para este sistema.
El resultado concierne a certificados dados para pesos particulares.

## 2. Menor dimensión en una configuración fija

Fijá las formas $m,d$ y los valores numéricos de todos los datos.
Fijá una solución $X$.
La variación $u$ se toma en el espacio de suma común variable de Isometría, §3.
En las ecuaciones homogéneas se impone $n(u)=0$.

En cada clase de igual valor agrupá las entradas $m_i$ y las duraciones $d_j$.
Incluí también los datos fijos de ese valor, excepto el total.
Un emparejamiento admisible identifica cada entrada con una duración o un dato de entrada.
También identifica cada duración restante con un dato de salida.
Cada etiqueta se usa una sola vez.

Sea $H_*$ el espacio de variaciones que igualan todas las etiquetas de cada clase.
En las clases que contienen datos fijos, esa variación común debe ser cero.
Tomá también $n(u)=0$.
Sea $H$ el espacio homogéneo para un emparejamiento admisible.
Entonces $H_*\subseteq H$.
Por tanto ningún emparejamiento en $X$ puede dar dimensión menor que $\dim H_*$.

Supongamos $H_*\ne H$.
Hay una clase con variaciones no todas iguales para algún $u\in H$.
Esa clase debe contener al menos una entrada y una duración.
En efecto, si falta una lista, todas sus etiquetas quedan fijadas por datos.
Además, alguna entrada y alguna duración de esa clase varían de modo distinto.
Si todas las comparaciones entre ambas listas dieran igualdad, la clase entera variaría igual.
Esto incluye sus datos porque cada uno ya tiene pareja.

Aplicá el intercambio de Rigidificación, §4, a esas dos etiquetas.
La dimensión baja exactamente una unidad y se conserva la isometría reducida.
Repetí hasta alcanzar $H_*$.
Esto prueba el criterio. $\square$

En particular, se puede rigidificar en $X$ exactamente cuando $H_*=0$.
Equivale a cortar la variedad afín del sistema en un punto.
Los cortes usados son todos los hiperplanos $m_i=d_j$ que pasan por $X$.
Esas igualdades incluyen las ajenas a las incidencias.
Si se conserva el emparejamiento durante un desplazamiento, se pueden buscar dichos puntos interiores.

## 3. Construcción

Usá la geometría, las etiquetas y los sitios originales $P_r$ de
[Segmento de cuarenta sitios](VERTICES_DE_INCIDENCIA.md), §2.
Hay once puntos y cinco ternas $012,034,056,135,146$.
Las otras rectas son las parejas restantes.
Escribí $T_r=P'_r$ para las pendientes originales.

Poné $W=17$, $S=4$, $U=30$.
Sustituí en el vector original los pesos $4,1,6$ por $W,S,U$ respectivamente.
La masa nueva es $n=9W+S+U=187$.
Hay 45 rectas y 84 duraciones individuales requeridas.
No coinciden sus masas.

Para $0\le r\le15$, si $P_r(0)=(x,y,z)$, usá
$$
 X_r(t)=\big(W+(x-4)W/4,\ S+U+(y-7)W/4,\ zW/4\big)+tT_r .
$$
Para los demás sitios usá
$$
 \begin{aligned}
 X_{15+i}&=(W+iW,S+U,(8-i)W) &&(1\le i\le7),\\
 X_{22+i}&=(W+iW,U,(8-i)W+S) &&(1\le i\le8).
 \end{aligned}
$$
Para $31\le r\le39$ usá $(W,y,8W+S+U-y)$, con los valores de $y$ siguientes.
$$
 W,2W,3W,4W,5W,5W+U,6W+U,6W+U+S,7W+U+S.
$$
Así $X_r'(t)=T_r$ para los cuarenta sitios.
Cada sitio suma $187$.

Para las formas iniciales conservá la cámara de la nota citada.
Es la de los sitios estrictos auxiliares
$$
                   161P_r(0)+(r,r,-2r).
$$
No se exige conservar todos esos órdenes en los sitios nuevos.
Se usan las desigualdades de incidencias.

Para emparejar, evaluá en $X(-1/2)$.
Agrupá por valor las entradas y duraciones.
En cada grupo, ordená las entradas lexicográficamente por los ausentes de la configuración auxiliar.
Ordená las duraciones por sitio y luego por eje.
Emparejá ambas listas hasta agotar la más corta.
Lo restante usa los datos de igual valor.

## 4. Resultado de la cuenta

El [programa](control_intercambios_interiores.py) verifica las afirmaciones numéricas siguientes.
Los datos sin emparejar son los requeridos.

| Masa | 4 | 17 | 21 | 30 | 34 | 47 | 51 |
|---|---|---|---|---|---|---|---|
| Rectas | 0 | 0 | 9 | 0 | 22 | 9 | 5 |
| Duraciones | 9 | 66 | 0 | 9 | 0 | 0 | 0 |

Las igualdades tienen espacio homogéneo generado por $T$.
Se comprueba $T$ por sustitución y el rango por eliminación modular.
Usamos las 120 coordenadas y las 40 ecuaciones de suma.
El rango módulo $1009$ es 119.
Esto da rango racional al menos 119 y la variación no nula prueba igualdad.

Las 240 incidencias recortan exactamente
$$
                              -2\le t\le0 .
$$
Así todo el segmento conserva el numerador.
La primera coordenada del sitio 3 es $85/2+t$.
Por tanto los únicos candidatos enteros son $t=-3/2,-1/2$.
Ambos dan sitios enteros.
Ningún extremo da sitios enteros.

## 5. Todas las cámaras en los dos puntos enteros

Fijá cualquiera de los dos puntos enteros anteriores.
En cada eje, los sitios con coordenadas iguales tienen pendientes iguales.
Por tanto $X(t+\varepsilon)$ sigue en la clausura de cualquier cámara que sirva en $X(t)$.
Esto vale para ambos signos de $\varepsilon$ suficientemente pequeño.
El numerador se mantiene por el §4.

Considerá ahora cualquier duración del sitio $p$ en el eje $i$.
Llamá $B$ al máximo de cero y las coordenadas $q_i$ tales que
$q_j>p_j$ para ambos $j\ne i$.
Esos candidatos estrictos siguen disponibles.
Todo candidato que pueda ganar en la cámara debe satisfacer
$$
 q\ne p,\qquad q_i\ge B,\qquad q_j\ge p_j\ (j\ne i).
$$
También admití el cero auxiliar si $B=0$.
Esta lista puede sobrecontar.
Cada candidato da una duración posible $p_i-q_i$ y su pendiente correspondiente.

Reuní las duraciones de esas listas y todas las masas de datos fijos.
Para los datos usá pendiente cero.
La tabla indica las masas obtenidas por pendiente.
En cada columna, cada masa aparece en una sola fila.

| Pendiente | $t=-3/2$ | $t=-1/2$ |
|---|---|---|
| $-2$ | $33,37$ | $31,35$ |
| $-1$ | $27,44$ | $26,43$ |
| $0$ | $4,17,21,30,34,47,51$ | $4,17,21,30,34,47,51$ |
| $1$ | $24,28,41$ | $25,29,42$ |
| $2$ | $31$ | $33$ |

Falta incluir las entradas de cualquier cámara admisible.
Cada entrada es afín sobre el desplazamiento $X(t+\varepsilon)$.
Allí debe coincidir con alguna duración o alguna masa de recta.
En efecto, la identidad del numerador obliga a esa coincidencia en cada punto.
Hay una cantidad finita de formas.
Dos formas afines distintas coinciden a lo sumo una vez.
Luego cada entrada coincide idénticamente con una de las formas indicadas.
Así la pendiente sigue determinada solamente por el valor.

Esto prueba $T\in H_*$ para toda cámara admisible.
Vale también para las formas de cualquier dominio de incidencias que contenga este punto.
En efecto, Incidencias activas, §3, da una cámara con las mismas formas.
Su clausura contiene el punto.
Por tanto, en ninguno de los dos puntos se puede rigidificar cambiando las parejas.

## 6. Recorridos que no aumentan la dimensión

El sistema inicial tiene dimensión libre uno.
Después de cualquier cambio permitido en los dos puntos, el nuevo espacio homogéneo contiene $T$.
Si la dimensión no aumenta, ese espacio sigue siendo la recta generada por $T$.
Así toda etapa de desplazamiento sigue en la misma recta afín.

Los siguientes parámetros con sitios enteros son $-5/2$ y $1/2$.
En ambos, la unión de cajas da los conteos por grado siguientes.

| Grado | 137 | 138 | 139 | 140 |
|---|---|---|---|---|
| Conteo | 9576 | 9700 | 9820 | 9928 |

El coeficiente de grado 140 de $1-(1-s)^3H(s)$ es entonces 8.
El numerador exigido tiene coeficiente 9 por las nueve rectas de masa 47.
Así no se alcanza ningún entero adicional por continuidad.
Esto cierra la inducción sobre las etapas del recorrido.

## 7. Reproducción

El [programa](control_intercambios_interiores.py) produjo este [registro](intercambios_interiores.log).
Usá Python 3.12 con aserciones activas y la biblioteca estándar.

~~~sh
python3 -B control_intercambios_interiores.py
~~~

El control reconstruye los ausentes mínimos por producto de cadenas.
Calcula las duraciones y fija 36 parejas.
Verifica las 205 filas homogéneas, el rango modular y las incidencias.
Para cada punto entero recorre todos los candidatos del §5.
Para los dos puntos exteriores enumera los monomios de los cuatro grados necesarios.
Estas cuentas intervienen en los §§4–6.
El criterio del §2 es independiente del cálculo.
