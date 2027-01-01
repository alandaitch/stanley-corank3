# Dos cuartetos en la geometría binaria de quince puntos

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano salvo la extensión indicada en §7.
Ningún humano revisó este texto. No hay prueba general de Stanley.

## 1. Quince pesos que pueden ser todos distintos

En $V=\mathbb F_2^4$ use los quince puntos no nulos.
Las rectas son las ternas $\{u,v,u+v\}$, para $u\ne v$.
Es la geometría binaria truncada a rango tres.
Los pesos son enteros positivos y cada punto se expande en tantas copias paralelas como su peso.

Elija un hiperplano lineal $W$.
Los siete puntos de $H=W\setminus\{0\}$ forman el plano de Fano.
Los ocho puntos de $A=V\setminus W$ forman un uniforme de rango tres.
Escriba
$$
                \Delta=\max_{x\in A}w_x-\min_{x\in A}w_x .
$$

**Teorema candidato DCBX1.** Si $w_h\ge\Delta$ para todo $h\in H$,
el vector $h$ de independencia del dual de la expansión es una O-sucesión pura.
En particular basta que el mayor peso de los quince puntos sea a lo sumo el doble del menor.

Se puede liberar el peso de dos centros de $H$ que se determinan a partir de $A$.
Los otros cinco admiten cotas individuales dadas por quince diferencias de cortes en §6.

El resultado usa los emparejamientos perfectos en $A$ dados por $x\leftrightarrow x+h$.
No requiere pesos repetidos en ningún estrato de una bandera.

## 2. Herramientas de dos ejes

Usaremos las siguientes formas de resultados anteriores.

Sea $Q$ un uniforme de rango tres de masa $D$ y $T$ un conjunto de centros de masa $S$.
Las únicas rectas largas que tocan ambos conjuntos son ternas de un centro y dos puntos de $Q$.
Para cada centro ordene una lista de los bloques de su emparejamiento en $Q$.
Un corte es la masa de un prefijo de bloques.
La escalera de una lista de masa $D$ es la unión de rectángulos de anchuras $(c,D-c)$ para sus cortes $c$.
Se usan exponentes desde cero.

Parta los centros en dos listas ordenadas $I,J$, ambas no vacías.
Usaremos las siguientes condiciones.

* Para cada transición a partir de un centro $h$ de $I$, todo corte tiene testigo en la fila siguiente con avance en $[0,w_h]$.
* Para $J$ los avances están en $[-w_h,0]$.
* Fije $p,q$ primero y segundo en orden no creciente de pesos de $Q$.
  La última pareja de la primera fila de $I$ contiene a $p$.
  La primera pareja de la primera fila de $J$ contiene a $q$.

El lema de [Cuatro centros sin condiciones de componentes](CUATRO_SIN_COMPONENTES.md), §2,
da un ideal puro de $Q$ que cabe por proyección en las dos primeras escaleras,
respectivamente en $(z,y)$ y $(x,z)$.
En efecto, el menor peso de cada pareja de la primera fila de $I$ no supera $w_q$.

El §2 de [Centros sobre dos ejes](CENTROS_SOBRE_DOS_EJES.md) inserta los de $I$ por losas en $x$ y los de $J$ por losas en $y$.
Trata inicialmente a $T$ como una recta, cualquiera sea su geometría original.
En cada inserción se traslada el ideal previo en el eje correspondiente por el peso del centro.
La nueva losa tiene ese espesor.
A las filas de $I$ se agrega al final un bloque con todos los centros precedentes, si los hay.
En $J$ ese bloque se coloca al principio.
La sección $z=D-1$ es exactamente la escalera de pesos de los centros en el orden
$$
                          U=(I\text{ invertida},J).                   \tag{1}
$$
No hay puntos con $z\ge D$.

Para recuperar la geometría verdadera de $T$ basta un ideal puro para ella que se proyecte en $(x,y)$ dentro de (1).
Trasládelo en $D$ por el eje $z$ y únalo al anterior.
El cierre se verifica en la sección indicada.
Cada maximal tiene grado $D+S-3$.
El cambio de serie es exactamente el de ese traslado.
En efecto, un soporte que toca $Q$ y tiene dos centros genera en ambas geometrías.
Si tiene menos, su condición de generar es la misma porque solo cambiaron rectas internas de $T$.
Los soportes contenidos en $T$ no generaban con $T$ colineal.
Su contribución nueva es la de la geometría verdadera de $T$ multiplicada por $t^D$,
al omitir las $D$ copias de $Q$.

## 3. La proyección de Fano a mano

**Lema candidato DCBX2.**
Con pesos positivos arbitrarios, el plano de Fano admite un ideal puro cuya proyección cabe en la escalera de cualquier orden de sus siete pesos.
El mismo ideal sirve simultáneamente.

Tome los puntos $P,Q$ de mayor y segundo mayor peso.
La recta de ambos tiene tercer punto $E=P+Q$.
Los cuatro puntos restantes constituyen un uniforme y cada uno de los tres centros define un emparejamiento perfecto en él.
Sean $a,b$ primero y segundo del uniforme en orden no creciente de peso.

Use el §2 con $I=(Q,E)$ y $J=(P)$.
En la fila de $Q$ ponga al final la pareja que contiene a $a$.
En la de $E$ ponga al principio la pareja que contiene a $a$.
El único corte propio aumenta en $w_a-w_d$, donde $d$ es un punto del uniforme.
En efecto dos parejas de emparejamientos distintos de cuatro puntos se cortan en un punto.
El avance está en $[0,w_Q]$.
En la fila de $P$ ponga primero la pareja que contiene a $b$.
Se cumplen las condiciones y la geometría de los tres centros ya es una recta.

La última losa, en el eje $y$, tiene espesor $w_P$.
Todos los maximales tienen exponente en $y$ al menos $w_P-1$.
En efecto, los de esa losa alcanzan el final del espesor y el ideal anterior fue trasladado por $w_P$.
Proyecte omitiendo el eje $y$ y llame $(x,y)$ a las coordenadas conservadas.
En masa total $S$ todo punto proyectado satisface $x+y\le S-w_P-2$.
Para cualquier orden de pesos el primer corte $c>x$ verifica $c\le x+w_P$.
En particular $c<S$ e $y<S-c$.
Esta es la inclusión requerida.

## 4. División en dos cuartetos

Volvamos a $H,A$.
Ordene $A$ de mayor a menor peso, desempatando de manera fija.
Mantenga ese orden total en los §§4–6, también al determinar los dos mayores de cada cuarteto.
Al ordenar de menor a mayor, use el orden total inverso, incluidos los empates.
Llame $p,q,r,s$ a los primeros cuatro puntos de $A$.

* Si $p+q+r+s=0$, tome $L=\{p,q,r,s\}$ y $R=A\setminus L$.
* En caso contrario, tome $R=\{q,r,s,q+r+s\}$ y $L=A\setminus R$.

Son dos planos afines de la misma dirección $K$, de dimensión dos.
En efecto, cada cuarteto de suma cero es una traslación de un plano lineal.
El complemento en $A$ es la otra clase de ese plano.
En ambos casos $p\in L$.

Ordene los puntos de $R$ de menor a mayor peso como $a,b,c,d$.
Escriba $\alpha,\beta,\gamma,\delta$ para sus pesos respectivos.
Las letras de $L$ en el orden
$$
                     (l_a,l_b,l_c,l_d)
                     =(a+h_0,b+h_0,c+h_0,d+h_0),\quad h_0=p+d
$$
terminan en $p$.
Ponga
$$
   u=w_{l_b},\qquad v=w_{l_c},\qquad
   \epsilon=v-u,\quad B=\gamma-\beta,\quad F=\delta-\alpha .
$$

**Dos intervalos.**
Se tiene
$$
                             |\epsilon|+B\le\Delta.                    \tag{2}
$$
En el primer caso, los pesos $u,v$ son ambos al menos $\gamma$.
En el segundo, el orden de $R$ es $(q+r+s,s,r,q)$.
Además $\{l_b,l_c\}=\{p+s+q,p+r+q\}$.
Ambos son puntos ajenos a $p,q,r,s$ porque los cuatro máximos no tienen suma cero.
En consecuencia $u,v\le\beta$.
En ambos casos los intervalos entre $u,v$ y entre $\beta,\gamma$ tienen interiores disjuntos.

## 5. Cuatro centros que cruzan los cuartetos

Los cuatro centros en $W\setminus K$ forman la lista $I$.
Su orden es
$$
                    l_a+a,\quad l_a+b,\quad l_a+c,\quad l_a+d .
$$
En cada fila tome como izquierdas las letras $(l_a,l_b,l_c,l_d)$.
Las derechas correspondientes son
$$
\begin{array}{cccc}
 a&b&c&d\\
 b&a&d&c\\
 c&d&a&b\\
 d&c&b&a
\end{array}                                                          \tag{3}
$$
por las sumas en el plano de cuatro puntos.
En la primera fila la última pareja contiene a $p$.

Se permite intercambiar los dos **bloques enteros** centrales de una fila.
Aplique la siguiente instrucción.

* Para $\epsilon>F$ o $\epsilon<-F$ no haga cambios.
* Para $0\le\epsilon\le F$ intercambie los centrales de la tercera fila.
* Para $-F\le\epsilon<0$ intercambie los centrales de la segunda fila.

El primer corte aumenta según la lista de pesos $\alpha,\beta,\gamma,\delta$ más una constante.
El tercero aumenta porque el peso que deja atrás decrece según $\delta,\gamma,\beta,\alpha$ más otra constante.
Todos sus avances están en $[0,\Delta]$.

Para el segundo corte reste la constante $w_{l_a}+u$.
Sin intercambio se obtiene la lista
$$
           \alpha+\beta,\quad \alpha+\beta,\quad
           \gamma+\delta,\quad \gamma+\delta .
$$
El salto es $F+B$, que no supera $\Delta$ si $F<|\epsilon|$ por (2).
Al intercambiar en la tercera fila su término pasa a $\alpha+\gamma+\epsilon$.
Los dos avances alrededor son $B+\epsilon$ y $F-\epsilon$.
Al intercambiar en la segunda, su término pasa a $\beta+\delta+\epsilon$.
Los avances alrededor son $F+\epsilon$ y $B-\epsilon$.
En cada rama son no negativos y no superan $\Delta$ por (2) y $F\le\Delta$.

## 6. Tres centros dentro de los cuartetos

Los centros de $J$ son los tres de $K\setminus\{0\}$.
Cada uno empareja por separado los puntos de cada cuarteto.
Sean $C$ el cuarteto que contiene a $q$ y $C'$ el otro.

En un cuarteto de masa $2m$, cada emparejamiento da dos bloques con masas $m-e,m+e$ para cierto $e\ge0$.
El emparejamiento que reúne a los dos mayores da una desviación $e$ máxima.
Esto vale también cuando hay empates.

Elija el primer centro $j_1$ que empareja a los dos mayores de $C$.
De los otros dos, elija para $j_3$ el de mayor desviación en $C'$.
Queda definido $j_2$.
En el orden $j_1,j_2,j_3$ indiquemos por $e_i$ las desviaciones en el cuarteto considerado.

Primero preparemos filas de avances positivos.
Ponga $C'$ antes de $C$ en cada fila.
En cada cuarteto elija la primera pareja para que sus masas formen la lista indicada, con $m$ propio del cuarteto.
$$
\begin{array}{c|ccc}
 C'&m-e_1&m+e_2&m+e_3\\
 C&m-e_1&m-e_2&m+e_3
\end{array}
$$
Ambas listas son no decrecientes por la elección de centros.
Toda pareja de un emparejamiento y toda pareja de otro del mismo cuarteto tienen exactamente una letra común.
Por ello cada avance no excede $\Delta$.
La frontera entre los cuartetos no se mueve.
En la primera fila ponga al final la pareja que reúne a los dos mayores de $C$.
Contiene a $q$, que es segundo de $A$.

Ahora invierta la lista de bloques de cada fila sin cambiar el orden de los centros.
Los avances pasan a $[-\Delta,0]$ y la primera pareja de la primera fila contiene a $q$.

Quedan cumplidas las hipótesis del §2 en $Q=A$, $T=H$ bajo las cotas de DCBX1.
El §3 aporta el ideal requerido de $H$ para la palabra concreta (1).
Se prueba DCBX1.

**Cotas individuales.**
Basta que cada centro que inicia una transición pese al menos el mayor valor absoluto de los avances en sus tres cortes propios.
Esto da nueve comparaciones en $I$ y seis en $J$.
En particular, los pesos de $l_a+d$ y $j_3$ son libres.
La proyección del §3 no les impone condiciones.

## 7. Alcance y controles

El argumento de las listas depende solo de las ternas mixtas.
Por ello se puede sustituir el plano de Fano por cualquier geometría simple sobre los siete centros con la propiedad de proyección.
Una recta la cumple con el ideal vacío.
Con asistencia de cómputo se obtiene toda geometría de rango tres sobre esos centros,
por [Giro con rectas largas](GIRO_LARGAS.md) aplicado a un centro de peso máximo.
La última losa implica la proyección como en el §3.
Esta asistencia no interviene para Fano.

El [control](dos_cuartetos_binarios_v2.py) revisa los avances con las $8!$
asignaciones de los pesos de uno a ocho y con todas las asignaciones de dos valores.
Además reconstruye cuatrocientos ideales para los quince puntos,
incluidas las proyecciones de Fano y los dos centros finales con pesos libres.
Compara los numeradores con los obtenidos por incidencias de rectas.
Véase el [registro](dos_cuartetos_binarios_v2.log).
Los ejemplos no intervienen en la prueba.

Para reproducirlos use Python 3.10 o posterior con aserciones activas.

~~~sh
python3 -B dos_cuartetos_binarios_v2.py | diff - dos_cuartetos_binarios_v2.log
~~~
