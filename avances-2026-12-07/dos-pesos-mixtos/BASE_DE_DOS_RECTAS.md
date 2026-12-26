# Una base con tres proyecciones prescritas para el exterior de dos rectas

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Considere un plano proyectivo finito de orden $q\ge3$ y dos rectas distintas.
Quite todos los puntos de ambas rectas.
Quedan $m=q(q-1)$ puntos de peso uno.
Ponga $d=q-1$.
El espacio restante tiene rango tres, pues $m>q+1$.
Sus rectas tienen estas longitudes.

- Las $q-1$ rectas restantes por el cruce tienen $q$ puntos cada una.
- Las otras $q^2$ rectas tienen $d$ puntos cada una.

Todas retienen al menos dos puntos, incluso para $q=3$.

Para enteros $a,b\ge2$, llame $P(a,b)$ a la escalera de $a$ partes iguales a $b$.
Sus exponentes ordinarios $(i,j)$ se caracterizan por
$$
           \lfloor i/b\rfloor+\lfloor j/b\rfloor\le a-2.
$$
Equivalentemente, con las coordenadas positivas $u=i+1,v=j+1$, se pide
$$
                      b\lceil u/b\rceil+v\le ab.                       \tag{1}
$$

**Teorema candidato a mano.**
Existe un ideal de orden puro de grado $m-3$ con la serie del dual del espacio restante y con las tres inclusiones simultáneas
$$
      \operatorname{pr}_{xz}\Gamma\subseteq P(q,d),\qquad
      \operatorname{pr}_{yz}\Gamma\subseteq P(q,d),\qquad
      \operatorname{pr}_{xy}\Gamma\subseteq P(d,q).
$$
La construcción solo usa el número de puntos y la distribución de longitudes de rectas.
En particular vale para la parte liviana de los dos ejemplos de [Dos rectas pesadas](DOS_RECTAS_PESADAS.md).

## 2. Regla para obtener los máximos

En los ejes $x,z$ use
$$
             E_m=\{(i,j)\in\mathbb N^2:i+j\le m-2\}.
$$
Escriba las celdas mediante sus coordenadas positivas $(u,v)=(i+1,j+1)$.
Parta cada columna del tablero en intervalos verticales de celdas.
Cada intervalo recibe la etiqueta $u+v$ de su extremo superior $(u,v)$.
La etiqueta debe crecer débilmente hacia arriba y a la derecha.

Según [Abanicos y piezas de Ferrers](ABANICOS_FERRERS.md), §5, cada extremo de etiqueta menor que $m$ da el máximo
$$
                        (u-1,\ m-u-v-1,\ v-1).                        \tag{2}
$$
Los extremos de etiqueta $m$ no dan máximos.
Para obtener la serie pedida basta que cada recta de longitud $l$ aporte al recuento una vez cada altura $1,\ldots,l-1$.
En efecto, un intervalo vertical de altura $j$ aporta $[j]=1+\cdots+t^{j-1}$ al perfil de las piezas.
La contribución de una recta simple de longitud $l$ es $\sum_{j=1}^{l-1}[j]$.
Por el §1 precisamos exactamente $d$ intervalos de altura $d$ y $q^2+q-1$ intervalos de cada altura $1,\ldots,d-1$.

## 3. Triángulos y bandas de cuadrados

Trace la cuadrícula de cuadrados de lado $d$ sobre $E_m$ desde el origen.
Una celda de coordenadas positivas $(u,v)$ tiene índices de cuadrado
$$
                 A=\lfloor(u-1)/d\rfloor,\qquad B=\lfloor(v-1)/d\rfloor.
$$
Con $A+B\le q-2$ los cuadrados están completos.
Con $A+B=q-1$ quedan $q$ copias trasladadas de $E_d$.
No quedan más celdas.

En cada copia de $E_d$ tome sus columnas completas.
Los extremos tienen etiqueta $m$.
En los cuadrados completos use bandas horizontales de altura $d$.
La banda de índice $B$ tiene $i=d-B$ cuadrados y $id$ columnas unitarias.
Numere esas columnas con $u=1,\ldots,id$ desde la izquierda.
Un corte $r$ en una columna de la banda deja un intervalo inferior de altura $r$ y otro superior de altura $d-r$.
Sin corte queda un solo intervalo de altura $d$.

**Banda inferior.**
Aquí $i=d$ y hay $d^2$ columnas.
Deje sin corte las columnas $u\equiv1\pmod q$.
La primera y la última están entre ellas, pues $d^2=1+(d-1)q$.
Hay $d$ columnas sin corte y $d-1$ huecos de $d$ columnas entre ellas.
En el hueco de índice $h$, de izquierda a derecha para $h=1,\ldots,d-1$, use la lista
$$
                         d-1,\ d-2,\ \ldots,\ 1
$$
repitiendo una vez más el término $h$ inmediatamente junto al original.

**Bandas superiores.**
En cada una lea desde el inicio la sucesión periódica
$$
                        d-1,\ d-2,\ \ldots,\ 1,\ d-1,\ \ldots
$$
y deténgase al completar las $id$ columnas.

## 4. Monotonía y perfil

Al subir la monotonía es inmediata.
Dentro de una banda, todo extremo de una columna de la derecha tiene en la columna anterior un extremo de la misma altura o una unidad más arriba.
Para el borde superior de la banda se usa la misma altura.
Para el primer corte se usa el corte anterior si se repite o baja una unidad.
Si vuelve a $d-1$, basta el borde superior de la banda.
En cualquier fila que cruce ambos intervalos, el aumento de uno en la abscisa compensa el posible descenso.
Más explícitamente, si una celda de la derecha termina en altura $v$, la celda a su izquierda pertenece a un intervalo que termina a lo sumo en $v+1$.
Esto prueba la monotonía en la banda.
En cada banda los triángulos diagonales se encuentran a la derecha de los cuadrados.
Allí la etiqueta ya es $m$, la máxima posible.

Las $d$ columnas sin corte dan todos los intervalos de altura $d$.
Para contar los demás, fije $1\le j<d$.
En la banda inferior el corte $j$ aparece $d$ veces.
En una banda superior de $i$ cuadrados, con $1\le i\le d-1$, la sucesión tiene $i$ períodos completos y $i$ términos adicionales, pues $id=i(d-1)+i$.
Para $i=d-1$ el último tramo adicional también es un período.
En esos tramos adicionales aparece $j$ precisamente si $i\ge d-j$.
Así en todas las bandas el corte $j$ aparece
$$
                       N_j=d+\frac{d(d-1)}2+j
$$
veces.
La cantidad de intervalos de altura $j$ en los cuadrados es $N_j+N_{d-j}=d^2+2d$.
Cuando $j=d-j$ cada corte da dos intervalos de esa altura, como requiere la suma.
Los triángulos aportan $q$ más.
En total se obtiene $d^2+2d+q=q^2+q-1$.
El §2 da la serie pedida.

## 5. Las tres proyecciones

Basta verificar las inclusiones en los máximos.
Use un extremo $(u,v)$ de etiqueta menor que $m$.
Sus coordenadas positivas en los tres ejes son $(u,m-u-v,v)$.

**Plano $xz$.**
El extremo procede de un cuadrado completo.
La condición $A+B\le q-2$ dice precisamente que está en $P(q,d)$.

**Plano $xy$.**
Por (1) se necesita
$$
                        v\ge q\lceil u/q\rceil-u.
$$
El lado derecho es a lo sumo $d$.
Solo hay que estudiar los cortes interiores de la banda inferior.
En una columna sin corte se alcanza $v=d$.
En la columna de posición $k=1,\ldots,d$ dentro de un hueco se tiene $u\equiv1+k\pmod q$.
El lado derecho es $d-k$, también para $k=d$.
El corte tiene altura al menos $d-k$ porque la lista descendente solo repite un término.
Así la proyección cabe en $P(d,q)$.

**Plano $yz$.**
Por simetría de (1) se necesita
$$
                        u\ge d\lceil v/d\rceil-v.
$$
Si $v$ es múltiplo de $d$ esto es inmediato.
En todo corte interior de altura relativa $r$, el lado derecho es $d-r$.
En las bandas superiores los primeros $d-1$ cortes tienen $r=d-u$ y para $u\ge d$ la desigualdad es automática.
La primera columna inferior no tiene corte.
En las siguientes $d-1$ columnas inferiores el corte es al menos $d-(u-1)$.
Esto prueba la última inclusión y termina la demostración.

## 6. Generador y control

La función de Python llamada base en el [programa](control_base_de_dos_rectas.py) recibe $q$ y devuelve los máximos como ternas de exponentes ordinarios en el orden $x,y,z$.
El [registro](base_de_dos_rectas.log) cubre los parámetros enteros $3\le q\le16$.
Es una comprobación de las identidades numéricas, sin suponer que exista un plano de cada orden ensayado.
El control no interviene en la demostración.

El programa comprueba las tres inclusiones en cada máximo y reconstruye la serie cerrando por divisores sobre el plano $xy$.
Compara cada grado hasta $m-3$ con el coeficiente correspondiente de
$$
              \frac{1-d\,t^{m-q}-q^2t^{m-d}}{(1-t)^3}.
$$
En grados mayores el numerador completo requiere otros términos.
En el intervalo ensayado basta esta expresión por la fórmula de [Abanicos y piezas de Ferrers](ABANICOS_FERRERS.md), §5.
Para $q=5$ resultan 72 máximos de grado 17 y 1000 monomios en total.
