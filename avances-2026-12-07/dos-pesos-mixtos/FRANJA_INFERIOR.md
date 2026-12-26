# Inserción de un rayo largo con una franja completa en el grado inferior

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Criterio de un paso

Use la geometría ponderada previa de rango tres de [Perfiles del camino](PERFILES_DEL_CAMINO.md).
Su masa es $D$.
Sea $G$ cualquier certificado previo, puro de grado $d=D-3$.
Se agrega un punto de peso uno.
Un rayo tiene masa $r\ge4$ y todos los demás tienen masa uno.
Se permite que los puntos de ese rayo tengan pesos diferentes.

**Teorema candidato a mano.**
Suponga que hay un ausente $\alpha=(a,b,c)\notin G$ de grado $D-r$ y que todos los monomios de grado $D-4$ con primera coordenada menor que $a$ pertenecen a $G$.
Entonces se puede insertar el punto desde el estado dado, mediante un paso tropical con camino.
Se pueden permutar los ejes para verificar la hipótesis.

El §5 de la referencia exige la franja completa en grado $D-3$ y permite insertar un peso arbitrario.
Aquí se pide la franja en un grado menos y se prueba un solo paso.
En particular, si $a>0$, todo monomio de grado a lo sumo $D-4$ con primera coordenada menor que $a$ está en $G$.
Basta completar el grado con la tercera variable.

## 2. Elección entre dos caminos

Seguimos las condiciones 1 a 4 de [Inserción tropical con un camino](INSERCION_CAMINO_TROPICAL.md), §2.
Escriba $P_l$ para el vértice del camino después de $l$ pasos.
En el plano de índices $(l,z)$ tome como $A$ la escalera pura de partes horizontales
$$
       \underbrace{1,\ldots,1}_{a+b},\quad r,\quad
       \underbrace{1,\ldots,1}_{c}.
$$
Así, un bloque de anchura $t$ que empieza en $l=e$ tiene altura $D-e-t$.
El último bloque, de altura cero, también se considera.

En todo camino usaremos $P_{a+b}=(a,b)$ y la primera coordenada nunca superará $a$.
Esto asegura tres de las cuatro condiciones.

- El primer punto ausente de cada bloque unitario tiene grado $D-1$, superior a $d$.
  En el bloque largo, el primer ausente corresponde exactamente a $\alpha$.
  Como $G$ es un ideal, esto da la condición 1.
- Para una esquina de $A$ con ambas coordenadas planas positivas, al restar una unidad de cada una queda grado $D-4$ y primera coordenada menor que $a$.
  Esto da la condición 2.
- La condición 3 es automática porque $A$ es puro.

Para la cuarta condición, sea $v=(P_l,z)\in G$.
Llame $i$ al eje del paso siguiente y $j$ al otro eje del camino.
Si $v_j=0$ no hay prueba.
En otro caso basta alguna de estas alternativas.
$$
          v+e_i\in A,\qquad v-e_j+e_i\in G,\qquad v-e_j+e_z\in G.       \tag{1}
$$
En el primer término se identifica $A$ con su imagen sobre el camino.
El primer término sirve siempre que $l+1$ esté en un bloque unitario, por el grado de $v+e_i$.
Sirve también dentro del bloque largo mientras se avance en ese mismo bloque, por la altura constante.
Por tanto solo queda estudiar la entrada en el bloque largo, en $l=a+b-1$.
Si $a+b=0$ no se requiere esa prueba.

**Primer camino.**
Dé $a$ pasos por $x$ y después siempre por $y$.
Si $a=0$ o $b=0$, el eje transversal en la entrada tiene coordenada cero y hemos terminado.
Suponga $a,b>0$.
En la entrada
$$
                       v=(a,b-1,z),\qquad i=y,\quad j=x.
$$
Cuando $|v|\le D-4$, el tercer término de (1) pertenece a $G$ por la franja.
En grado $D-3$ solo hay un candidato,
$$
                     v_*=(a,b-1,c+r-2).
$$
Si este candidato está ausente, no hace falta probarlo.
Si pertenece a $G$ y falla (1), queda necesariamente ausente
$$
                  u_* = v_*-e_x+e_y=(a-1,b,c+r-2).                    \tag{2}
$$

**Segundo camino cuando falla el primero.**
Dé $a-1$ pasos por $x$, luego $b$ por $y$, uno por $x$ y después siempre por $y$.
En la entrada $i=x$, $j=y$.
El único candidato de grado $D-3$ es $u_*$, ausente por (2).
Para los puntos de grado a lo sumo $D-4$ vuelve a servir el tercer término de (1), pues ahora la primera coordenada se mantiene en $a-1$.

Así uno de los dos caminos satisface las cuatro condiciones.
La inserción de peso uno da la serie pedida y un ideal puro.
La firma sobre los maximales anteriores es monótona por las propiedades de los sectores.
Los maximales nuevos que no son imágenes pertenecen al camino y cumplen la regla de la recta.
En efecto, si alguno violara esa regla, al restar el paso prohibido se obtendría un punto del sector correspondiente por monotonía.
Entonces el maximal sería imagen de ese punto, imposible.

## 3. Aplicaciones a los estados

**Rayo de masa cuatro.**
Toda geometría previa con los rayos indicados y $r=4$ admite el paso desde cualquier certificado previo.
En particular se cumple $E(1)$ de [Extensión por estados](../../avances-2026-11-29/extension/RESULTADO.md), §1, cuando los pesos son uno y se prolonga una recta de cuatro puntos sin tocar ninguna otra recta previa.
También se aplica si el único rayo de masa cuatro es un punto de ese peso.

Para verlo, sea $K$ la mayor masa de una recta previa.
Se tiene $K\ge4$.
Si el rayo largo consta de un solo punto, basta tomar cualquier recta previa por él.
Por rango tres, la masa de cada punto es estrictamente menor que $K$.
La fórmula del numerador de [Abanicos y piezas de Ferrers](ABANICOS_FERRERS.md), §5, muestra que en grado $D-K$ hay un déficit respecto de la capa completa igual al número de rectas de masa $K$.
Así existe un ausente en ese grado.
Cualquier múltiplo suyo de grado $D-4$ sigue ausente.
Entre todos los ausentes de grado $D-4$ elija uno de primera coordenada mínima.
Se cumplen las hipótesis del §1.

**Una sola recta de al menos cuatro puntos.**
Con pesos unitarios se puede prolongar esa recta sin tocar ninguna otra recta previa, desde cualquier certificado previo.
En efecto, si su longitud es $r$, hasta grado $D-4$ solo ella aporta un término de déficit.
Por la misma fórmula hay un único ausente de grado $D-r$.
Sus múltiplos agotan el déficit posterior hasta grado $D-4$.
Así ningún ausente de grado $D-4$ tiene menor primera coordenada que el ausente de grado $D-r$.
Las otras rectas pueden incluir cualquier familia de ternas compatible con la geometría.

**Una recta adicional de cuatro puntos.**
Se permite también esa recta además de la prolongada, con pesos unitarios y cualquier número de ternas.
Si $r=4$ vale la primera aplicación.
Para $r>4$ el único ausente $\alpha$ de grado $D-r$ aporta sus múltiplos en grado $D-4$.
El déficit en este último grado es exactamente uno más que el número de esos múltiplos.
Sea $\beta$ el único ausente adicional.
Por suma de grados, algún eje $i$ satisface $\beta_i\ge\alpha_i$.
Tómelo como primer eje.
Se verifica la franja del §1.
Esta observación surgió en la revisión independiente.

## 4. Control

El [programa](control_franja_inferior.py) produjo este [registro](franja_inferior.log).
Para $D=5,6,7$ enumeré todos los ideales puros no vacíos de grado $D-3$ y todos los ausentes y masas de rayo que satisfacen las hipótesis del §1.
No se exigió una geometría de origen.
Construí la unión de la imagen de $G$ con $A$.
Comparé esa unión con los divisores de sus elementos de grado $D-2$, comprobé la serie y verifiqué la monotonía y la regla de la recta directamente sobre las caras.

| $D$ | $r$ | Sirve el primero | Se necesitó el segundo |
|---:|---:|---:|---:|
| 5 | 4 | 19 | 0 |
| 6 | 4 | 578 | 8 |
| 6 | 5 | 38 | 0 |
| 7 | 4 | 26469 | 556 |
| 7 | 5 | 2155 | 24 |
| 7 | 6 | 75 | 0 |

En todos los casos bastaron los dos caminos.

Hay un ejemplo con geometría en el que el primer camino falla para los ejes indicados.
Sobre siete puntos de peso uno use las rectas $0123,045,146$ y complete con parejas ordinarias.
Agregue el nuevo punto a la primera.
Tome $\alpha=(1,1,1)$ y genere $G$ por los monomios de grado cuatro salvo los tres múltiplos de $\alpha$ y los dos exponentes $(0,1,3),(0,0,4)$.
El ideal tiene serie $1+3t+6t^2+9t^3+10t^4$, la requerida por esas rectas.
El único ausente de grado tres es $\alpha$.
Para el primer camino falla (1) en $v_*=(1,0,3)$.
El segundo funciona por el §2.
Este ejemplo no descarta caminos distintos ni permutaciones de los ejes.
