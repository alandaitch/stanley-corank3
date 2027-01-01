# Inserción por proyecciones y hojas de Pasch

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Escaleras

Sea $Q$ una geometría simple de rango a lo sumo tres.
Cada punto $p$ tiene peso entero positivo $a_p$ y la masa total es $n$.
Trabajamos con el vector $h$ del dual de la expansión.
En rango tres un certificado puro se da por sitios enteros positivos $v$ de suma $n$.
El sitio representa el monomio de exponentes $v-\mathbf1$ y sus divisores.
En rango menor usamos el ideal de orden vacío.

Para $(i,j,k)$ cíclico en $(1,2,3)$ consideremos una lista $O_i(Q)$ de los puntos.
Los cortes de la lista son las sumas parciales de los pesos.
Decimos que el certificado admite la lista en el lado $i$ si cada sitio $v$
tiene algún corte $t$ que cumple
$$
                 v_j\le t,\qquad v_k\le n-t .                      \tag{1}
$$
Así la proyección de los exponentes en $j,k$ cabe en la escalera de la lista.
El ideal vacío admite cualquier lista.
La condición se refiere solo a los sitios.
No se pide una partición del triángulo para el certificado dado.

## 2. Sustitución en las esquinas

Dividamos $Q$ en dos o tres clases no vacías con índices distintos elegidos entre $\{1,2,3\}$.
Escribamos $Q_i$ para la clase de índice $i$, vacía si falta.
Denotemos su masa por $W_i$.
En cada clase no vacía supongamos dado un certificado con lista admisible $O_i(Q_i)$.
Toda recta larga entre clases debe ser una terna con un punto por clase.
Esas ternas deben formar una anticadena en el producto de las tres listas.
Con dos clases no se admite ninguna recta larga entre ellas.

**Teorema candidato HDPX1.** Hay un certificado para $Q$.
Además fijemos un índice $i$.
Si todas las clases admiten listas en el lado $i$ con los mismos certificados,
se puede usar para $Q$ la lista
$$
               O_i(Q_k)\ O_i(Q_i)\ O_i(Q_j).                         \tag{2}
$$
La conclusión vale simultáneamente para todos los índices que cumplan la hipótesis.
Omitimos las listas vacías.

Por tanto podemos usar estas clases como hojas de un árbol de
[Particiones planas](PARTICIONES_PLANAS.md), PPLX2, si admiten las tres listas.
Para una sola unión basta pedir la lista enfrentada al centro en cada clase.

### Los sitios de la construcción

Supongamos rango tres, pues en rango menor basta el vacío.
Primero hagamos cada clase colineal por separado.
Conservemos exactamente las rectas entre clases, incluidas las ordinarias.
Esto sigue definiendo una geometría de rango tres.
En efecto, no cambian las parejas entre clases.
Con dos puntos en una clase y uno exterior ya hay una terna independiente.
Si todas las clases son unitarias no hicimos cambios.

Apliquemos PPLX1 y los §§3–4 de su prueba, también con dos clases.
Usamos un solo triángulo por esquina no vacía.
La construcción provisional da un ideal $G_0$.
Para la clase $Q_i$ escribamos $P_i=n-W_i$.
El lado de contacto con su esquina está en $x_i=P_i$.
Por la subdivisión del polígono central, cada corte propio $0<t<W_i$
de $O_i(Q_i)$ proporciona un sitio de $G_0$ con
$$
                  x_i=P_i,\qquad x_j=t,\qquad x_k=W_i-t .             \tag{3}
$$
Aquí y en lo sucesivo $x$ indica coordenadas de sitios.
En efecto, los tres valores son positivos y cada corte da un vértice.
Ningún sitio de $G_0$ tiene $x_i>P_i$.
Las únicas posiciones de la partición con esa desigualdad
que son vértices pertenecen al borde exterior.

Agreguemos todos los sitios del certificado $G_i$ de cada clase no vacía,
trasladándolos por $P_i e_i$.
En exponentes desde cero, el conjunto de divisores queda dado por
$$
               G=G_0\ \sqcup\ \bigsqcup_i(G_i+P_i e_i).              \tag{4}
$$
En efecto, los exponentes de una pieza trasladada satisfacen $u_i\ge P_i$.
Esto los separa de $G_0$.
Dos de estas desigualdades son imposibles porque $P_i+P_j\ge n$.
Todo descenso dentro de una pieza está permitido.
Al descender por debajo de $P_i$, basta considerar un sitio original $v$ de $G_i$.
Tomemos el corte dado por (1) en esa clase.
El sitio (3) cubre todos los divisores del trasladado con $u_i<P_i$.
Esto prueba (4).
Todos los sitios nuevos tienen suma $n$ y coordenadas positivas.

### La serie

Para una restricción $R$ no vacía de masa $D$ usemos
$$
 A_R(t)=\sum_{p\in R} t^{D-a_p}
       +\sum_{L\text{ recta de }R}
         \left(t^{D-w_L}-\sum_{p\in L}t^{D-a_p}\right),\qquad
 T_R=1-|R|+\sum_{L\text{ recta de }R}(|L|-1).
$$
La masa de $L$ se denota por $w_L$.
En particular $A_R=1$ y $T_R=0$ para una clase colineal o un punto.
El numerador del certificado es $1-A_R(t)-T_R t^D$.
Esto incluye el vacío en rango menor.

Al deshacer la colinealidad provisional cambia solo el perfil interno de cada clase.
En $A_Q$ se sustituye $t^{P_i}$ por $t^{P_i}A_{Q_i}(t)$.
En $T_Q$ se agrega $T_{Q_i}$.
Así el cambio de numerador es
$$
           \sum_i t^{P_i}\big(1-A_{Q_i}(t)-T_{Q_i}t^{W_i}\big),
$$
sumando sobre las clases no vacías.
Esto es exactamente lo añadido en (4).

### Las proyecciones resultantes

Fijemos ahora el lado $i$ como en el enunciado.
Los sitios provisionales admiten (2).
En efecto, todos provienen del polígono central.
Por PPLX, §3, cada uno es $\pi(u)$ con $u_l$ corte de $O_l(Q_l)$.
En una clase vacía tomamos $u_l=0$.
El corte $t=W_k+u_i$ de (2) satisface
$$
  x_j=W_k-u_k+u_i\le t,\qquad
  x_k=W_i-u_i+u_j\le W_i-u_i+W_j=n-t .
$$

Para un sitio agregado, sea $s$ su corte en el lado $i$ de la clase original.
Si viene de $Q_k$ usemos $t=s$.
Si viene de $Q_i$ usemos $t=W_k+s$.
Si viene de $Q_j$ usemos $t=W_k+W_i+s$.
Son cortes de (2).
En detalle, para $Q_k$ se tiene $n-t=P_k+W_k-s$.
Para $Q_j$ se tiene $t=P_j+s$ y $n-t=W_j-s$.
Para $Q_i$ las dos cotas locales solo aumentan.
Esto prueba (1) y completa HDPX1. $\square$

## 3. Hojas dadas por intervalos

**Lema.** Si un orden de los puntos sirve para
[Alturas por intervalos](ALTURAS_POR_INTERVALOS.md), §§1 o 4,
su certificado admite en los lados $1,2,3$ respectivamente
el orden directo, el inverso y el directo.

En efecto, escribamos $s_h$ para las sumas parciales.
Los bloques de esa construcción tienen esquinas superiores, en coordenadas desde uno,
$$
             (s_h,\ H_{hl},\ n-s_{l-1}),\qquad
                  H_{hl}\le s_{l-1}-s_h .
$$
Los máximos tienen suma $n$, luego en ellos vale la igualdad.
Para el lado uno tomemos $t=s_{l-1}$.
Para el lado dos usemos $t=n-s_{l-1}$ en la lista inversa.
Para el lado tres tomemos $t=s_h$.
Se verifica (1) en cada caso. $\square$

## 4. La configuración de Pasch

**Corolario candidato HDPX2.** En PPLX2 se admiten hojas de Pasch con pesos individuales libres.
Sus tres listas se pueden elegir según este apartado.
En particular se puede tomar una unión disjunta de estas configuraciones con puntos sueltos,
sin ninguna recta larga adicional y sin condiciones sobre los pesos.
También se admiten las ternas entre hijos de HDPX1.

Denotemos los puntos por $0,1,2,3,4,5$.
Las rectas largas son
$$
                    012,\qquad 034,\qquad 135,\qquad 245.
$$
Elijamos las etiquetas de modo que $a_4$ sea mínimo.
En efecto, las cuatro ternas se identifican con los vértices de $K_4$.
Cada uno de los seis puntos corresponde a la arista entre sus dos ternas.
Toda permutación de los vértices induce un automorfismo.
Además podemos pedir $a_3\le a_2$ mediante $(0\ 5)(2\ 3)$, que fija $4$.

Consideremos la lista
$$
                       0,\ 1,\ 2,\ 4,\ 3,\ 5.
$$
Apliquemos el criterio de dos intervalos de Alturas, §3.
La recta $012$ es consecutiva.
Para $034$ el hueco empieza en $1$ y se pide $a_1\ge a_4$.
Para $135$ empieza en $2$ y se pide $a_2\ge a_3$.
Para $245$ termina en $3$ y se pide $a_3\ge a_4$.
Las demás cotas son triviales.
El lema del §3 proporciona las tres listas, incluso si hay empates.
Con HDPX1 se obtiene el corolario.
Para la unión sin ternas adicionales basta un árbol binario. $\square$

No se deduce de esto que todo sistema de ternas de grado máximo dos
admita tal descomposición.

## 5. Ensayos auxiliares

El [programa](control_hojas_de_pasch.py) requiere Python 3.10 o posterior con las aserciones activas.
Véase el [registro](hojas_de_pasch.log).
Se prueban las 720 permutaciones de pesos desde uno hasta seis.
Se agregan las 729 asignaciones de pesos desde uno hasta tres.
Para cada Pasch se elige un etiquetado permitido.

Se prueban también 120 árboles de dos niveles, con 240 uniones.
En el primer nivel se unen dos o tres configuraciones de Pasch.
El segundo nivel agrega un punto y, en la mitad, una hoja colineal.
En cada unión ternaria se elige una capa o una subfamilia suya.
En total se agregaron 1 916 ternas.

Se comprueban los contactos (3), las tres proyecciones y las parejas de puntos.
Las alturas de todos los divisores permiten comprobar cada coeficiente del numerador.
El total fue de 35 534 sitios, sin discrepancias.
Los ensayos no intervienen en la prueba a mano.
