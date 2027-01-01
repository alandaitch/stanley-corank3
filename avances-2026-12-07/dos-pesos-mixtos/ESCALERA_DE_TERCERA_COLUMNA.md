# Escalera de tercera columna para intercambiar fases

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Conservemos el marco de
[Intercambiar fases](INTERCAMBIAR_FASES_DE_COLUMNAS.md), IFC.
En la simplificación ponderada de $N$, de rango tres sin lazos, una recta $A$
contiene los centros y los $e$ exteriores tienen peso común $b$.
Las multiplicidades son los pesos de la simplificación.

**Teorema candidato ETC1, a mano.**
Si $1\le c<b$ y
$$
                             b=2c-\gcd(b,c),
$$
basta que haya suficientes centros de peso $c$ para que el vector $h$ de
independientes de $N^*$ sea una O-sucesión pura.
La cantidad suficiente solo depende de $e,b,c$.
No se restringen los pesos de los demás centros ni el número de caídas.

Por ejemplo, valen $(b,c)=(5,3),(7,4),(9,5)$.
IFC1 cubre la congruencia opuesta, con $b\bmod c=\gcd(b,c)$.

## 2. Un caso de contacto que admite intercambio

En la notación del §2 de IFC cada columna es de ancho $b$.
Si la columna $i$ termina en la fila $Y_i$, su etiqueta es $ib+Y_i$
módulo $c$. Usamos rectángulos ordinarios de altura $c$ y ancho $b$.
Marcamos la esquina superior derecha de cada uno y se mide la edad por
la distancia mínima hasta una marca avanzando arriba o a la derecha.
Un intercambio usa la contribución de varios rectángulos ordinarios,
cambia dos etiquetas entre sí y conserva todas las otras.
Como en IFC, §3, se separan verticalmente las operaciones y las listas
por al menos $3b$ filas, con rectángulos ordinarios entre ellas.
Las columnas ajenas al intercambio también llevan rectángulos ordinarios
a las alturas en que se realiza.

Pongamos
$$
                  b=c+r,\qquad 0<r<c,\quad a=c-r .
$$
Tomemos tres columnas consecutivas de etiquetas $\alpha,\beta,\beta$,
con
$$
             s=(\alpha-\beta)\bmod c,\qquad 0<s<r.                   \tag{1}
$$
Si hay una cuarta columna a la derecha de etiqueta $\theta$, sea $u$ el
entero entre uno y $c$ congruente con $\theta-\beta-b$ módulo $c$.
En ese caso pedimos además $u\ge a$.

**Lema candidato ETC2.**
Con estas hipótesis podemos intercambiar las dos primeras etiquetas.
Se conserva la tercera y se usan seis rectángulos ordinarios además
de los de separación y ajuste de bases.

La condición (3) de IFC falla para el intercambio directo.
En efecto la primera fila de marca ordinaria de la tercera
columna por encima de la base de la segunda está a distancia $a$,
mientras que el intercambio directo pide al menos $s+a$.
Aquí se cambia también la marcación de la tercera.

### Las tres columnas

Trabajamos en coordenadas locales con las abscisas de uno a $3b$.
Se empieza en la fila siguiente a la base y se termina en la cima indicada.

| Columna | Base | Cima |
|---|---:|---:|
| Primera | $0$ | $2c-s$ |
| Segunda | $-r-s$ | $c+a$ |
| Tercera | $-2r-s$ | $2a-s$ |

Son bases posibles tras una traslación y el ajuste con rectángulos ordinarios.
En efecto las diferencias de etiquetas entre la primera y la segunda,
y entre la tercera y la segunda, son respectivamente $s$ y cero módulo $c$.
Los aumentos de altura son
$$
                    2c-s,\qquad 2c+s,\qquad 2c .
$$
Se obtiene el intercambio requerido.

Marquemos las tres esquinas superiores derechas.
En la segunda columna agreguemos
$$
                     P=(b+s,c-s),\qquad Q=(b+c,c).
$$
En la tercera agreguemos
$$
                     T=(2b+c,a-s).
$$
Las sumas de coordenadas de las seis marcas se ordenan de menor a mayor
como sigue, nombrando las esquinas por su número de columna.
$$
                  P,\quad 1,\quad Q,\quad T,\quad 2,\quad 3.
$$
En efecto estas sumas son
$$
 b+c,\quad b+2c-s,\quad b+2c,\quad 2b+c+a-s,\quad 2b+c+a,\quad
                          3b+2a-s .
$$
Para cada celda elegimos la primera marca alcanzable de esa lista.

### Contactos con las demás piezas

Las bases decrecen hacia la derecha, por lo que las marcas ordinarias
anteriores a estas tres columnas no pueden servir a sus celdas.
Las marcas ordinarias posteriores en cada columna están por encima de su
esquina superior derecha y en la misma abscisa.
Si hay cuarta columna, la primera marca suya por encima de la base
de la tercera tiene coordenadas $(4b,-2r-s+u)$.
Su suma supera o iguala la de la esquina de la tercera columna,
pues la diferencia es $b+u-2c=u-a$.
Las marcas más a la derecha en el tramo ordinario tienen abscisa al menos
$5b$ y para servir alguna celda de la pieza deben superar la fila $-2r-s$.
Las de operaciones posteriores están separadas en altura por al menos $3b$.
Así basta comparar las marcas propias de la pieza.

En la dirección inversa, en el borde derecho de cada columna las celdas
ordinarias necesitan a lo sumo $c-1$ pasos verticales.
Al cruzar a una columna del intercambio, las marcas más próximas
horizontalmente en la primera y la tercera están al menos a $c$ pasos.
En la segunda solo $P$ puede estar más cerca.
Pero desde la primera columna las celdas ordinarias anteriores pueden
alcanzar su esquina a altura a lo sumo cero y $P$ está a altura positiva.
Las ordinarias posteriores ya están por encima de $P$.
Al subir dentro de una misma columna, ninguna de las nuevas marcas
tiene menor suma que la esquina ordinaria de la base.
Para la segunda columna la menor suma propia es $b+c$ en $P$,
frente a $b+c-s$ de su base.
Para la tercera es $2b+c+a-s$ en $T$, frente a $2b+a-s$ de su base.

## 3. Histograma de la pieza

Escribamos $[j]=1+z+\cdots+z^{j-1}$ para $j>0$ y $[0]=0$.
Se cuentan las contribuciones por las celdas dirigidas a cada marca.

### Primera columna y parte de la segunda

La cima de la primera columna sirve sus $c$ filas superiores.
En las demás $c-s$ filas se usa $P$.
En la segunda columna las primeras $s$ abscisas hasta la fila $c-s$
también usan $P$. La altura allí es $b$.
En total dan
$$
                   [b][c]+z^s[b][c-s]+[s][b]=2[b][c].
$$

### Resto de la segunda

La marca $Q$ sirve las abscisas de $b+s+1$ a $b+c$ hasta la fila $c$
y las $s$ anteriores desde la fila $c-s+1$ hasta la $c$.
La suma es
$$
       [c-s][b+s]+z^{c-s}[s]^2
                        =[b][c]-z^c[r][s].                        \tag{2}
$$
Para verlo, al primer término se le puede escribir
$[c-s][b]+z^b[c-s][s]$ y se usa $[b]=[c]+z^c[r]$.

En las $r$ abscisas restantes de esa columna se usa $T$ hasta la
fila $a-s$, lo que da $c$ filas. Por encima queda una altura $c+s$
servida por la segunda esquina. Esta también sirve las primeras $c$
abscisas de la columna en las filas que superan la $c$.
El total de estas tres partes es
$$
 \begin{aligned}
       z^c[r][c]+[r][c+s]+z^r[c][a]
       &=[c]\big(z^c[r]+[r]+z^r[a]\big)+z^c[r][s]\\
       &=[c][b]+z^c[r][s].
 \end{aligned}
$$
Con (2) se tienen otros dos productos $[b][c]$.

### Tercera columna

Es un rectángulo de ancho $b$ y alto $2c$.
La marca $T$ sirve abajo a la izquierda un rectángulo de ancho $c$
y alto $b$. La diferencia de sumas entre la tercera esquina y $T$
es $c$. Por ello la cuenta es
$$
                   [b][2c]+(1-z^c)[c][b]=2[b][c].
$$
Se completa la prueba de ETC2. $\square$

## 4. Permutaciones

Para ETC1 se tiene $a=\gcd(b,c)$ y $r=c-a$.
Dos etiquetas cualesquiera difieren en un múltiplo de $a$,
incluso después de procesar listas completas como en IFC, §4.
Por tanto $u\ge a$ es automático.

Probemos por inducción desde la derecha que se pueden intercambiar
las etiquetas de dos columnas vecinas cualesquiera.
Si son iguales basta permutar los índices exteriores asociados.
La última pareja admite el intercambio directo de IFC, §3.
En otro caso, por inducción podemos permutar las etiquetas del sufijo
que comienza en la segunda columna del par.

Denotemos las tres etiquetas por $\alpha,\beta,\gamma$, desde la
izquierda, y pongamos
$$
             s=(\alpha-\beta)\bmod c,\qquad t=(\gamma-\beta)\bmod c.
$$
Si $s=r$ el valor de $v$ de IFC es cero y se admite el intercambio directo.
Si $0<s<r$, esa regla pide $h\ge v$, con $h=t+a$ y $v=s+a$.
Así solo falta $t<s$.

Cuando $t=0$ se aplica ETC2.
Cuando $0<t<s$ realizamos los pasos
$$
 \begin{aligned}
    (\alpha,\beta,\gamma)&\longrightarrow(\alpha,\gamma,\beta)
                       \longrightarrow(\gamma,\alpha,\beta)\\
                       &\longrightarrow(\gamma,\beta,\alpha)
                       \longrightarrow(\beta,\gamma,\alpha)
                       \longrightarrow(\beta,\alpha,\gamma).
 \end{aligned}
$$
El primero, tercero y quinto se hacen en el sufijo.
En el segundo los valores directos de IFC son $v=s-t+a$ y $h=c-t+a$,
y en el cuarto son $v=t+a$ y $h=s+a$.
Ambos intercambios se permiten.

Con esto se alcanza cualquier permutación en una cantidad acotada de
operaciones en función de $e$.
El resto de IFC, §4, se aplica sin cambios de fondo.
Se ordenan los exteriores por incrementos no decrecientes para cada
lista y se mide la reserva por el aumento de la cima máxima sobre
la suma de las bases de las listas y de las capas simples no usadas.
La nueva pieza, tras ajustar las bases desde la tercera columna,
aumenta la cima máxima en menos de $4b$ desde esa referencia.
Este nuevo coste también está acotado por los parámetros de ETC1.
El ajuste final con rectángulos ordinarios y la cuenta por área se
mantienen. Esto prueba ETC1. $\square$

## 5. Control auxiliar

El [programa](control_escalera_de_tercera_columna.py) adapta el control
de IFC, ahora con los tres métodos del §4.
En 70 tableros con hasta siete exteriores se procesaron 259 listas.
Se aplicó ETC2 en 215 oportunidades, el intercambio directo en 2 275 y
el procedimiento recursivo de cinco pasos en 337.
Se comprobaron 14 805 008 celdas sin diferencias con las cuentas por rectas.
Se reproduce el [registro](escalera_de_tercera_columna.log)
con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_escalera_de_tercera_columna.py | diff - escalera_de_tercera_columna.log
~~~
