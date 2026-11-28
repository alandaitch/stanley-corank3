# Un orden de borrado puede exigir arbitrariamente muchos ejes

**Teorema.** Para todo $k\ge2$ existe una configuración proyectiva racional de rango tres con pesos unitarios.
En cierto orden, sus primeros $k$ centros requieren ejes distintos en cualquier pila por tramos.
También existe una ponderación estrictamente decreciente en ese orden con la misma obstrucción.
En particular, permitir tres direcciones y borrar siempre el punto más pesado falla.

**Cota necesaria.** Si dos filas $s<t$ comparten eje, su proyección exige contener la escalera posterior.
Desplazamientos positivos en el plano transversal solamente hacen más exigente esa inclusión.
Sin esos desplazamientos, cada corte posterior $b$ requiere un corte anterior en $[b,b+D]$.
Aquí $D$ suma los pesos de los centros entre $s+1$ y $t$, inclusive.
La condición sale comparando ambas coordenadas de una esquina.
Si cada salto entre cortes posteriores vale al menos $b_0$, un corte anterior alcanza
como máximo $1+\lfloor D/b_0\rfloor$ cortes posteriores.

**Construcción.** Pongamos $q=2^{k-1}-1$, $r=q+3$; para $k=2$ también podemos tomar $q=3,r=6$.
Tomemos la rejilla racional $0\le x<r$, $0\le y<q$ en coordenadas afines enteras.
Agreguemos al infinito los $k$ puntos correspondientes a pendientes $u_i=2^i-1$, $0\le i<k$.
Son las ternas proyectivas $(1,u_i,0)$.
Borrémoslos en ese orden antes que los puntos de la rejilla.
La rejilla restante tiene rango tres.

Las rectas afines por el centro $i$ quedan parametrizadas por $y-u_i x$.
Para cada $x$, los $q$ valores consecutivos forman un intervalo entero.
Como $u_i\le q$, la unión carece de huecos.
Aparecen exactamente $q+(r-1)u_i$ valores.
La recta del infinito aporta otro grupo salvo para el último centro.
La cantidad de cortes propios es entonces
$$c_i=q+(r-1)u_i-\mathbf1_{i=k-1}.$$
La identidad $u_{i+1}=2u_i+1$ da $c_{i+1}-2c_i\ge r-1-q-1>0$.
Así $c_t>2^{t-s}c_s\ge(t-s+1)c_s$ para todo $s<t$.
Con pesos unitarios, la cota necesaria da exactamente el extremo derecho como máximo.
Ningún par de los primeros $k$ centros puede compartir eje. □

**Pesos estrictos.** Sea $m=rq+k$. Elijamos $B>km$.
Distribuyamos los pesos $B,\ldots,B+m-1$ sin repetir.
Demos los $k$ mayores a los puntos del infinito en orden decreciente.
Los demás pesos se pueden ordenar arbitrariamente sobre la rejilla.
Cada salto entre cortes pesa al menos $B$ y $D\le(t-s)(B+m-1)<(t-s+1)B$.
La cota para el número de cortes alcanzables sigue siendo $t-s+1$.
Esto demuestra la segunda afirmación.

**Ejemplo más chico con cuatro direcciones.** Basta una rejilla $11\times5$.
Usamos las pendientes cero, vertical, dos y cinco, en ese orden.
Las cantidades de cortes son $5,11,25,54$.
Para pesos estrictos damos $314,313,312,311$ a los centros y $256,\ldots,310$ a la rejilla.
Las seis desigualdades se verifican como arriba.
[Control por incidencias](direcciones_rejilla.py) · [Reconstrucción independiente](../local/rev_rejilla_c.py).

Esta obstrucción se refiere al orden elegido. El caso unitario cumple Stanley por el teorema del dual simple.
