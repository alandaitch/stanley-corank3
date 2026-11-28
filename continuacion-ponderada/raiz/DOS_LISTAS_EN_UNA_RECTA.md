# Dos listas independientes de puntos sobre una recta

Conservemos la recta $L$ y los exteriores $U$ de [anclas dominantes](ANCLAS_DOMINANTES.md).
Ninguna triple exterior es colineal. Todos los pesos son positivos.
Escribamos $V=w(U)$ y $d=\gcd(w_u:u\in U)$.
Los puntos activos son los puntos de $L$ sobre alguna secante de $U$.
El resto puede agregarse al final con pesos independientes.

**Teorema.** Repartamos los activos entre dos listas, ordenadas en sentido de incorporación.
A cada activo $p$ asignemos una composición de su partición exterior.
Sus fronteras propias forman $C_p$. Al pasar de $p$ a $q$ en su lista, exijamos
$$\forall t\in C_p\quad\exists u\in C_q\cup\{V\}:\quad t\le u\le t+w_p.\tag{1}$$
Si existen tales órdenes, el dual admite un ideal puro.
Para los primeros activos pedimos conjuntamente que sus escaleras contengan las dos proyecciones del núcleo uniforme.
Siempre existen órdenes iniciales adecuados para dos emparejamientos arbitrarios.
Pueden elegirse libremente los órdenes posteriores cuando alcanzan las cotas numéricas siguientes.

**Corolario.** En cada lista basta $w_p\ge m_q-d$ entre consecutivos, con $m_q$ la mayor parte exterior.
En particular, hasta dos activos tienen pesos completamente libres.
Los demás pueden tener pesos independientes cualesquiera desde $M+N-d$.
Aquí $M,N$ son los dos mayores pesos exteriores.
No hay límite sobre el número de activos ni sobre sus cantidades de secantes.

**Prueba.** Las composiciones exteriores son emparejamientos parciales, con las clases sobrantes individuales.
El [teorema de los dos centros](../local/CICLOS_DE_DOS_CENTROS.md) construye la semilla uniforme.
En efecto, su prueba sólo usa ambos emparejamientos al verificar las dos proyecciones del núcleo.
El orden elegido para cada pared se orienta midiendo los cortes sobre el eje compartido $Z$.
Invertir los grupos y complementar todos los cortes mantiene el mismo diagrama.
Pasamos directamente a esa orientación antes de comprobar (1).
Con una sola lista alcanza una pared del uniforme, ordenando sus parejas consecutivamente.
Con ambas listas vacías, todos los puntos de $L$ son libres al inicio o principales después.

Demos a las dos listas normales $X,Y$.
Escribamos $D$ para el peso de los activos ya incorporados.
La pared de cada próximo activo tiene su parte común $L$ al final, de peso $D$.
Cuando $D=0$, se omite esa parte.
Sus rectángulos en el plano correspondiente tienen anchuras $(V+D-t,t)$.
Los cortes posibles son los exteriores y también $V$ cuando $D>0$.
La proyección del ideal corriente cabe en cada una de las dos paredes pendientes.

Incorporemos un activo $p$ de masa $a$ sobre su eje.
Trasladamos el ideal anterior por $a$ y anteponemos $a$ pisos de la pared de $p$.
La contención previa da cierre. Todos los máximos posibles tienen el mismo grado.
La [identidad por soportes](MARCAS.md) calcula el polinomio correcto.

En la pared de la otra lista, la parte final aumenta en $a$.
Cada rectángulo exterior gana $a$ en la dirección trasladada.
Esto cubre toda la proyección alta.
La proyección de los pisos bajos tiene anchura hasta $a$ en esa dirección.
Sobre $Z$ alcanza a lo sumo $V$.
El corte $V$ ahora existe y proporciona el rectángulo $(D+a,V)$ requerido.

Sobre el eje propio, la nueva proyección queda contenida en la antigua pared de $p$.
Si sigue otro activo $q$, una esquina antigua de corte $t$ requiere un corte $u$.
Sus dos desigualdades son exactamente $t\le u\le t+a$.
Para $t=V$, sirve el nuevo corte $V$. Para los demás sirve (1).
Por inducción ambas paredes siguen disponibles.
Se puede intercalar ambas listas en cualquier orden que preserve sus órdenes internos.

El último activo incorporado es ahora un centro de su certificado.
Podemos agregar los puntos no activos como extensiones principales sobre $L$.
Con un único activo, el primero se agrega libremente y luego se prolonga esa recta.
Con hasta dos exteriores usamos la [construcción para dos rectas](../local/MARCO_SIN_INTERIOR.md).

Para el corolario, elegir el primer corte $u\ge t$ siempre funciona si $w_p\ge m_q-d$.
En efecto, si $u>t$, el predecesor vale a lo sumo $t-d$.
Cada salto de la composición de $q$ mide hasta $m_q$.
Además, cualquier parte exterior pesa a lo sumo $M+N$.
Colocamos los dos pesos libres como últimos de listas diferentes.
Ninguno participa entonces como peso limitante de una transición. $\square$

**Alcance para núcleos diferentes.** La inducción vale igualmente con exteriores colineales en triples.
Basta aportar una semilla pura para $U$ con ambas proyecciones iniciales verificadas.
Los tamaños $m_q$ se calculan en las particiones exteriores efectivas.

[Reconstrucción de los ideales y sus vectores](dos_listas_en_recta.py)

[Revisión independiente](../hall/rev_dos_listas_recta.py) · [Registro](../hall/rev_dos_listas_recta.log)
