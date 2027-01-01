# Una familia cíclica con tres ternas por punto

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Resultado

Tomemos $n\ge7$ puntos numerados módulo $n$.
Las únicas rectas largas son
$$
                 \{i,i+1,i+3\},\qquad i\in\mathbb Z/n .
$$
Las seis diferencias dirigidas $\pm1,\pm2,\pm3$ son distintas.
Así cada pareja pertenece a una terna como máximo.
Las demás parejas completan la geometría de rango tres.
Cada punto pertenece a tres ternas.

**Teorema candidato CITX1.** Este sistema admite un árbol de
[Particiones planas](PARTICIONES_PLANAS.md), PPLX2, con hojas individuales
si y solo si $n=8m$ con $m\ge2$.

**Corolario candidato CITX2.** Para $n=8m$, $m\ge2$, y pesos individuales enteros positivos arbitrarios,
el vector $h$ de independencia del dual de la expansión es una O-sucesión pura.
También se pueden reincorporar ternas con un punto nuevo según
[Caminos y ciclos](CAMINOS_DE_DOS.md), CDSX3.

La necesidad en CITX1 se refiere solo al árbol y a las ternas prescritas.
No excluye un cambio de incidencias que conserve el perfil.
Tampoco excluye otros certificados de Stanley.

## 2. La raíz sobre tres elementos

En la raíz de cualquier árbol de PPLX2, asignemos los tres residuos módulo tres a los hijos.
Con dos hijos usamos solo dos residuos distintos.
Cada terna tiene tres colores iguales o tres distintos.
En ambos casos la suma es cero en $\mathbb F_3$.
En particular, los colores $f_i$ dan una solución no constante de
$$
                        f_i+f_{i+1}+f_{i+3}=0.
$$

Toda sucesión solución con índices enteros y valores en $\mathbb F_3$ se determina por tres entradas iniciales.
Hay tres soluciones constantes.
El vector periódico
$$
                         (1,0,0,2,0,1,1,2)
$$
da otra, de período mínimo ocho.
Sus ocho traslaciones, y las que se obtienen sumando uno o dos,
dan veinticuatro soluciones distintas.
En efecto, ninguna traslación puede sumar una constante no nula,
pues iterar ocho veces debería sumar cero.
Junto con las constantes se tienen las $3^3$ soluciones.
Por tanto una solución no constante requiere $8\mid n$.
Esto recoge la factorización $x^3+x+1=(x-1)(x^2+x+2)$ en $\mathbb F_3$.

Para $n=8$, por traslación y nombres de colores basta el vector escrito.
En las tres listas quedan los puntos de residuos
$X=\{1,2,4\}$, $Y=\{0,5,6\}$ y $Z=\{3,7\}$.
Las ternas transversales por 3 emparejan los puntos de $X,Y$
mediante $(1,0),(2,5),(4,6)$.
Las que pasan por 7 usan $(4,5),(1,6),(2,0)$.
Cada emparejamiento debe ser estrictamente decreciente para los mismos dos órdenes.
Entre dos listas de tres elementos solo hay una biyección decreciente.
Los emparejamientos difieren, lo cual descarta ocho.

## 3. Etiquetas para las ternas transversales

Sea $n=8m$, $h=m-1\ge1$, $T=10m$.
Escribamos $j_i$ para el punto $8i+j$ con $0\le j<8$ e índices $i$ módulo $m$.
En fórmulas numéricas tomemos siempre $0\le i\le h$.
Usemos las listas $X,Y,Z$ del §2 repetidas $m$ veces.
Definamos
$$
 t_i=T\ (i<h),\quad t_h=-hT,\qquad
 s_i=T+1\ (i>0),\quad s_0=-h(T+1),\qquad
 b_i=(3T+1)i .
$$
Ordenemos cada lista por las etiquetas crecientes siguientes.

| Lista | Punto | Etiqueta |
|---|---|---|
| $X$ | $1_i$ | $b_i-s_i$ |
| $X$ | $2_i$ | $b_i$ |
| $X$ | $4_i$ | $b_i+t_i$ |
| $Y$ | $0_i$ | $-i-b_i+s_i$ |
| $Y$ | $5_i$ | $-i-b_i$ |
| $Y$ | $6_i$ | $-i-b_i-t_i$ |
| $Z$ | $3_i$ | $i$ |
| $Z$ | $7_i$ | $i-t_i$ |

Se cumplen $b_{i+1}=b_i+2t_i+s_{i+1}$ e
$(i+1)\bmod m=i+s_{i+1}-t_i$, incluido $i=h$.
Las ternas de $3_i$ usan las parejas
$(1_i,0_i),(2_i,5_i),(4_i,6_i)$.
Las de $7_i$ usan
$(4_i,5_i),(1_{i+1},6_i),(2_{i+1},0_{i+1})$.
Por sustitución, las seis ternas tienen suma de etiquetas cero.

Las etiquetas son distintas dentro de cada lista.
Para verlo escribamos cada una como $uT+v$.
Basta distinguir los pares $(u,v)$ porque las diferencias de términos constantes tienen magnitud menor que $T$.
En $X$ las etiquetas ordinarias tienen pares $(3i-1,i-1),(3i,i),(3i+1,i)$
omitiendo el primero en cero y el último en $h$.
Cumplen $u-3v\in\{2,0,1\}$.
Las dos excepciones $(h,h),(2h,h)$ tienen $u-3v<0$ y son distintas.
En $Y$ cambiemos todos los signos.
Los puntos $5_i,6_i,0_{i+1}$ para $i<h$ tienen pares
$(3i,2i),(3i+1,2i),(3i+2,2i+1)$.
Los términos restantes tienen pares
$(3h,2h),(2h,2h),(h,h)$.
Los dos últimos son los únicos con $u=v>0$.
En $Z$ basta separar los negativos, los enteros de cero a $h$ y $h+hT$.
La igualdad de sumas da por tanto la anticadena.

## 4. Construir las listas dentro de los hijos

Quedan como ternas internas
$$
          \{1_i,2_i,4_i\}\quad\text{en }X,\qquad
          \{5_i,6_i,0_{i+1}\}\quad\text{en }Y .
$$
En $Z$ no hay ninguna.
Usaremos dos operaciones de PPLX2.
Podemos concatenar bloques sin ternas entre ellos mediante nodos binarios.
También podemos separar tres bloques consecutivos cuando una sola terna los atraviesa,
con una entrada por bloque y todas las otras ternas internas a bloques.
Esa terna forma sola la anticadena.
Podemos exponer los bloques en ese orden asignándolos a los hijos según PPLX, (1).
Dentro de cada bloque basta imponer el orden sobre ese mismo lado.
Una terna aislada con puntos libres admite cualquier orden, como en CDSX2.

En $X$ las dos primeras entradas son $2_0,4_0$.
Para $h\ge2$ las dos últimas son $1_h,2_h$.
En efecto, $h(T+1)>T$ y $h(T+1)<b_h-(T+1)$.
También $b_{h-1}+T<b_h-(T+1)$ y $b_h-hT<b_h$.
Para $h=1$ la entrada $4_h$ precede a $2_h$ y sigue a $1_h$.
Entonces el orden es $2_0,4_0,1_0,1_1,4_1,2_1$.
Las ternas de $X$ forman directamente dos bloques consecutivos.

Para $h\ge2$, $b_h-hT<b_h-(T+1)$.
Separemos las dos primeras entradas como dos bloques unitarios y dejemos el resto junto.
Solo atraviesa la terna de índice cero.
En el último bloque aislemos análogamente las dos últimas entradas.
Solo atraviesa la terna de índice $h$.
Las ternas restantes son consecutivas por la tabla, ignorando las dos entradas ya libres.
Podemos asignar esas entradas libres a los bloques contiguos respetando sus posiciones.
Así se realiza $X$.

En $Y$ usemos las magnitudes de las etiquetas con signo cambiado, en orden decreciente.
Pongamos $D=3T+2$.
Las ternas con $i<h$ ocupan intervalos disjuntos
$$
                [Di,Di+2T+1].
$$
La terna especial de índice $h$ tiene valores
$$
                Dh,\qquad (2T+2)h,\qquad (T+1)h.
$$
Para $h=1$ los dos primeros valores encabezan la lista.
Basta aislarlos como en $X$.
Para $h\ge2$ sea $j=\lceil h/2\rceil$.
Entonces
$$
                     (T+1)h<Dj\le (2T+2)h.
$$
La primera cota sigue de $D>2(T+1)$.
La segunda sigue de $j\le 2h/3$ para $h\ge2$.
Aislemos $Dh$ al principio de la lista.
Dividamos el resto según sea el valor al menos $Dj$ o menor.
Ningún intervalo ordinario cruza esa división.
Solo atraviesa los tres bloques la terna especial.
En cada bloque quedan ternas consecutivas, salvo entradas libres.
Esto completa las listas, la prueba de CITX1 y el corolario. $\square$

## 5. Control auxiliar

El [programa](ciclo_de_ternas.py) usa el constructor de [Caminos](caminos_de_dos.py).
Verifica los cierres de la recurrencia entre siete y doscientos puntos.
Construye los árboles de los diecinueve múltiplos de ocho desde 16 hasta 160.
Con dos elecciones de pesos por tamaño, comprueba los numeradores completos.
Se verificaron 175 294 maximales.
La prueba a mano es independiente de estos ensayos.
Reproducí el [registro](ciclo_de_ternas.log) con Python 3.12 y aserciones activas.

~~~sh
python3 -B ciclo_de_ternas.py | diff - ciclo_de_ternas.log
~~~
