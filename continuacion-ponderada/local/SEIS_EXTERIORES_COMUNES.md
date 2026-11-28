# Hasta siete puntos comunes fuera de una recta con pesos independientes

**Teorema.** En la simplificación de rango tres, sean hasta siete puntos exteriores a una recta $A$.
Supongamos que esos puntos exteriores tienen una multiplicidad común positiva $b$.
Los puntos sobre $A$ pueden tener pesos enteros positivos arbitrarios e independientes.
Entonces el vector $h$ del dual es una O-sucesión pura.

Denotemos el conjunto exterior por $Q$ y su cardinal por $k$.
Podemos suponer $Q$ de rango tres.
Si $Q$ es colineal, el [teorema para dos rectas](../raiz/DOS_RECTAS_COMPLETO.md) alcanza directamente.
También quedan cubiertos los tamaños $k=1,2$.

## Particiones y paredes del núcleo

Cada punto $p\in A$ divide $Q$ en grupos según sus rectas.
Sea $\pi_p$ la partición de $k$ por sus cardinalidades.
Un grupo de cardinalidad superior a uno es exactamente una recta de $Q$.
Dos centros diferentes nunca usan la misma recta de $Q$.
Las particiones pueden repetirse cuando intervienen otras rectas de las mismas cardinalidades.

Dividiremos los tipos $\pi_p$ presentes en hasta dos listas.
En cada lista, toda partición refina la anterior, dividiendo sus partes en subpartes.
Una vez ordenados los grupos iniciales, todos los siguientes pueden conservar sus cortes.
En efecto, la siguiente composición se obtiene subdividiendo cada parte previa.
Duplicar un tipo en su lista tampoco cambia los cortes.
Omitir cualquier tipo conserva los cortes iniciales en las nuevas composiciones.
Así, un certificado para un superconjunto de tipos sirve para cualquier subconjunto.

Construimos primero un ideal puro para $Q$ con pesos uno. Su grado maximal es $D=k-3$.
Dadas las dos primeras particiones, buscamos una composición ordenada para cada una.
Si falta una lista, omitimos su restricción.
Para cada máximo con exponentes $(x-1,y-1,z-1)$ se cumple $x+y+z=k$.
Las condiciones necesarias para las paredes que usaremos son
$$z\le v_1\le k-x,\qquad z\le v_2\le k-y,$$
para algún corte propio $v_i$ de la composición correspondiente.
Son exactamente las condiciones de pertenencia a las escaleras $XZ$ y $YZ$.

Al dilatar las cajas del ideal por $b$, todas las proyecciones conservan su pertenencia.
La dilatación produce el polinomio del espacio $Q$ de pesos comunes $b$.
Ahora incorporamos a todos los puntos de $A$ en sus respectivas listas.
La [inducción por dos paredes](../raiz/DOS_LISTAS_EN_UNA_RECTA.md) admite cualquier peso de inserción.
Requiere que todo corte previo $v$ tenga un corte posterior en $[v,v+w_p]$.
Al refinar, sirve el mismo $v$. La inducción sólo requiere ambas paredes iniciales sobre $Q$.
Por tanto también rige cuando $Q$ contiene triples o rectas más largas.

## Cobertura finita de las incidencias

Enumeramos primero los multisets posibles de longitudes de rectas de $Q$.
Las rectas de longitud dos completan las parejas.
El máximo $K$ tiene hasta $k-1$ puntos. Toda otra longitud $l$ cumple $l\le k-K+1$.
En efecto, una secundaria aporta al menos $l-1$ puntos fuera de la máxima.
Pidiendo parejas fuera de la máxima obtenemos además
$$\sum_{L\ne L_0}\binom{|L|-1}2\le\binom{k-K}2.$$
La enumeración mantiene todos los inventarios compatibles con estas condiciones necesarias.
No exige que cada inventario virtual tenga realización.

Fijado el número $n_l$ de rectas de $Q$ con longitud $l$, recorre subconjuntos de tipos.
Si $m_l(\pi)$ cuenta partes de tamaño $l$, toda familia presente satisface para $l\ge2$
$$\sum_{\pi\text{ presente}}m_l(\pi)\le n_l.$$
Sólo contamos una copia por tipo. Las otras copias reales consumen rectas adicionales.
También, si $m_l(\pi)<n_l$, existe una recta de tamaño $l$ que evita ese centro.
Sus $l$ puntos pertenecen a distintos grupos. Luego $\pi$ tiene al menos $l$ partes.
Estas condiciones enumeran un superconjunto de todas las incidencias admisibles.

Basta comprobar sus familias maximales por inclusión.
Cada tipo de una familia se asigna a una de las dos listas.
Probamos todas las asignaciones por cantidad creciente de partes.
Dos particiones distintas comparables tienen cantidades distintas de partes, así este orden alcanza.
Se permite añadir un tipo si admite dividir la última partición en sus nuevas partes.
El programa comprueba las divisiones por todos los subconjuntos de las partes finas.

Para certificar las paredes, enumeramos todas las permutaciones de las partes de cada cabeza.
Guardamos los exponentes de grado $D$ que satisfacen simultáneamente sus dos ventanas.
El posible ideal está determinado por su conjunto de máximos en ese grado.
Enumeramos sus subconjuntos de cardinal $h_D$.
Calculamos sucesivamente todos los divisores inmediatos hasta grado cero.
Aceptamos sólo cuando el conteo coincide con $h_j$ en cada grado $j$.

El $h$ requerido se determina sin suponer la conjetura.
Hasta grado $D$ su numerador tridimensional es
$$1-\sum_{L\subset Q}z^{k-|L|}.$$
La suma recorre las rectas del núcleo.
Las correcciones puntuales comienzan en grado $k-1$.
Dividir por $(1-z)^3$ proporciona todos los $h_j$ necesarios.

| $k$ | Familias maximales comprobadas | Pendientes |
| --- | ---: | ---: |
| 3 | 1 | 0 |
| 4 | 2 | 0 |
| 5 | 5 | 0 |
| 6 | 17 | 0 |

El [enumerador](exteriores_en_dos_listas.py) recorre exactamente los dominios anteriores.
Produce un certificado para cada familia hasta seis puntos.

## El séptimo punto

Para $k=7$, la misma enumeración resuelve 46 familias maximales.
Cuatro familias requieren una semilla distinta.
En todas ellas el núcleo $Q$ contiene una cuádruple y exactamente $m$ triples.
El entero $m$ puede ser uno, dos o tres.
Todos sus posibles tipos figuran en estas dos listas, salvo $(4,1,1,1)$:
$$
(2,2,2,1),(2,2,1,1,1),(2,1,1,1,1,1),(1,1,1,1,1,1,1);
$$
$$
(3,2,1,1),(3,1,1,1,1).
$$
Cada lista está ordenada por refinamiento.
El centro $p$ del tipo $(4,1,1,1)$, cuando existe, es único.
En efecto, debe pertenecer a la única cuádruple de $Q$.
Lo incorporamos inicialmente con su peso $a$.
Si falta, usaremos la misma semilla con $a=0$.
Entonces la cuádruple no contiene ningún centro, por la lista de tipos posibles.

Tenemos tres pisos $s=1,2,3$, cada uno de espesor $b$.
En cada uno, escribamos $d_s=2$ si $s\le m$ y $d_s=1$ después.
La composición, en este orden, es
$$d_sb,\ a,\ \underbrace{b,\ldots,b}_{7-s-d_s}.$$
Esto es el [tablero de un centro](../raiz/TABLERO_DE_RAYOS.md), tomando principal el rayo de cuatro.
Los demás rayos son unitarios. Por tanto la parte distinguida constante pesa $a$.
Las únicas exteriores no ordinarias de la semilla son las $m$ triples.
Una sola cadena de longitud uno, etiquetada $m$, cubre la demanda $E_1=m$.
El tablero tiene cuatro filas de altura tres, suficientes para los dos usos de $m$.
Las composiciones son compatibles: cada corte conserva su posición o pierde exactamente $b$.
Al poner $a=0$, omitimos su parte y sus cortes duplicados.
Las composiciones siguen anidadas.
Su polinomio es el de $Q$: se conserva exactamente el aporte de sus $m$ triples.
El telescopado de los pisos aporta la cuádruple principal.

Ordenamos las cabezas posteriores con cortes exteriores $b(1,3,5)$ y $b(1,2,4)$ respectivamente.
Se agrega el corte $7b$ si $a>0$, por la parte común final.
Comprobamos las ventanas incluso después de especializar $a=0$.
Sea $v$ la suma ordinaria anterior al corte, en unidades $b$.
Entonces las anchuras ordinarias son $v,7-s-v,s$.
Para las paredes primera y segunda pedimos respectivamente
$$s\le u\le7-v,\qquad s\le u'\le s+v.$$
Aumentar una anchura en $a$ aumenta también el peso de la parte común final.
Por ello las mismas elecciones de cortes siguen sirviendo.

En $s=1$, ambos conjuntos contienen uno y $1\le v\le5$.
En $s=2$, sirve el corte dos en la segunda pared.
En la primera sirve tres, pues $1\le v\le4$.
En $s=3$, la primera usa tres, pues $v\le3$.
La segunda puede usar cuatro, pues $v\ge1$.
Las dos paredes quedan preparadas para las listas enteras.
Todo primer tipo realmente presente refina su cabeza.
Las multiplicidades y ausencias posteriores se admiten igual que antes.
Esto concluye el caso de siete y la demostración. □

## Reproducción y límites

```sh
python3 exteriores_en_dos_listas.py 3 4 5 6
python3 dos_listas_seis_real.py
```

El [ensayo con incidencias](dos_listas_seis_real.py) materializa las dos listas y todas las cajas.
Comprobó 160 espacios cubiertos por el teorema, además de 40 con siete exteriores.
Los pesos sobre $A$ incluyen valores inferiores al peso común. [Registro](dos_listas_seis_real.log)

Los [cuatro perfiles de siete](exteriores_en_dos_listas.log) requirieron el cambio de semilla explicado.
El [control exacto de pisos](semilla_siete_recta.py) verifica sus tres composiciones. [Registro](semilla_siete_recta.log)
El [ensayo con pesos libres](rev_semilla_siete_real.py) reconstruyó otras 105 geometrías difíciles.
Cincuenta y cinco carecían de centro en la cuádruple. [Registro](rev_semilla_siete_real.log)

Una búsqueda previa intentó un orden común de los puntos de la recta.
Quedaron 222 particiones de rectas sin ese testigo ni las dos listas directas.
La nueva semilla cubre también esos casos. [Registro](sonda_siete_en_recta.log)

El [revisor de incidencias](../raiz/geometrias_recta_libre.py) enumeró directamente geometrías exteriores hasta siete puntos.
Recorrió las posibles particiones inducidas por todos sus centros. [Registro](../raiz/geometrias_recta_libre.log)
La [auditoría de la semilla](../hall/rev_semilla_tres_pisos.py) verificó su identidad bivariada por soportes generadores.
[Registro independiente](../hall/rev_semilla_tres_pisos.log)
