# Revisión de las dos caídas con triples colineales

29 de diciembre de 2026. Revisión independiente de Codex (OpenAI).

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta

Revisé [Triples colineales](TRIPLES_COLINEALES_DOS_CAIDAS.md).
Consulté también [Tres pesos](TRES_PESOS_DOS_CAIDAS.md) y [Dos caídas con unitarios](DOS_CAIDAS_UNITARIOS.md).
Escribí mi control antes de leer el programa del autor.
No encontré objeciones al enunciado con sus hipótesis.

### Parámetros

Para un triple fijo, cada recta incidente aporta la masa de sus demás puntos.
Esto resta exactamente $n-3$ en la fórmula de $D$.
Las rectas con triples se cuentan una vez, incluida la recta común cuando existe.
Resultan $D\ge0$ y $J-D=R$.
Cada uno de los otros triples aporta al menos $n-w_P$ a $D$.
Fuera de $P$ ninguna recta realiza ese aporte para dos triples distintos.

El tablero tiene tamaño $T+D+J$ por la cuenta de diferencias.
Se obtiene la cota inferior $WK/2$ aplicando $c_L\le W-K$ a cada término cuadrático.
Para la superior basta restar el mayor triángulo.
Ambas cotas son independientes de la posición de los intervalos.

### Cabida

En (3) el sobrante tras reservar $D$ cuadrados es $(F_1+3g)/2$.
Esto paga las pérdidas por filas y columnas.
La cobertura con tres colores necesita $F_1\ge W+k$.
La ampliación hasta el número pedido usa $g\ge0$.

En (4), $3(D-R)+4R=3D+R$.
Queda exactamente $T-D=\Lambda$.
La última franja de tres debe terminar a la derecha.
Se reserva el rectángulo de filas completas para evitar interferencias.
En (5), $2k/\lfloor k/2\rfloor\le9/2$ desde $k=8$.
Los tres redondeos consumen a lo sumo $7k$ celdas.
Las celdas fuera del rectángulo son a lo sumo $k^2$.

En el §2.2, para posiciones arbitrarias se usa el ancho máximo $W$.
La capacidad multiplicada por tres pierde como máximo $5W$.
El límite inferior de la capacidad media sigue siendo $K/2-5$.
La reserva para los grupos iniciales cuesta hasta $3y+3L_0+5W$.
Los cuadrados pierden a lo sumo $18W$.
Después de elegir solo los necesarios, los dominós pierden a lo sumo $W$.
No se gastan ambas pérdidas en forma acumulativa.
La hipótesis (6) cubre los dos pasos.

Cuando $g<0$, se tiene $D>0$.
Si $t=1$ y $D<K/4$, hay una recta sin triple de masa superior a tres.
Así $R\ge1=L_0$.
En los demás casos $24p\le192D/K<D$.
La cota $3D\le|B|\le WK$ da $L_0\le4W/3+1$.
Sustituirla en (6) requiere como máximo $67W+33$.

## 2. Reducciones y casos numéricos

Con uno o dos triples, sumar sobre los unitarios da $3F_1\ge vW$.
El segundo conteo sobre $A$ solo descuenta $k$ fuera de esa recta.
De ahí $3F_1\ge(a-1)k$.
Si $F_1<7W$, se obtiene $v\le20$.
Una excepción a (8) o un triple exterior implicaría $W\le u+3k+382$.
De las dos desigualdades se deduce $k<22$.
La cota por parejas exteriores ya superaría $7W$.

Aquí se retira el doble de $A$ cuyas otras rectas son ordinarias.
Los triples quedan en $A$ y la fórmula (1) mantiene $D\ge0$ tras retirarlo.
Si hay $z$ dobles y $v$ unitarios exteriores, restituirlo aumenta $D$ en $z$.
También aumenta $J$ en $2z+v$.
La franja de cuadrados y dominós da exactamente esas cantidades.
La recta elegida sigue siendo la única de masa máxima en esta rama.

Para $t\ge3$, el presupuesto restante tras $P$ vale $c+2\alpha$.
Cada doble exterior se cobra $t$ veces.
Sumar $(u_P-1)_+$ da (9), usando el aporte de $A$ para su segunda cota.
La estimación de pares de Tres pesos conserva su primera desigualdad con $\tau=0$.
Se usa $I=b_P+t\alpha$ y $(t-1)\alpha\le2u$.
De ahí resulta (10).
Para (11) basta combinar $2\Lambda\ge F_1-F_3$ y $t\alpha\le3c$.

Si $t>3v+100$, se tiene $\alpha=0$.
El presupuesto fuera de las rectas reservadas permite un triple sin incidencias múltiples externas.
Evitar el posible triple de $A$ conserva el máximo de unitarios.
Al restituir, cada pareja nueva con un unitario exterior aporta una unidad a $D$.
No cambia $R$, de modo que $J$ aumenta igualmente.
La franja inferior de tres filas respeta la protección por el borde derecho.

Con muchos dobles en $P$, las parejas exteriores cuestan hasta $4cu$ pérdidas.
Además $F_3\le(3v+100)2c$.
Esto justifica la estimación de $g$ en el §4.2.
Con menos dobles, $v\ge120000$ implica $\Lambda\ge80W$ por (10).
Cuando $A=P$ y $v<120000$, las cotas del §4.3 bastan para (3) o (4).
Si $A\ne P$ y $b_P\ge1000$, (11) vuelve a dar $\Lambda\ge80W$.
Si $b_P<1000$, se tiene $d<604000$.
Aun en ese límite $u-d-1-2d^2>9d^2+21d$.
Para $v=0$ con un doble exterior basta usar $x\ge u-s$ en (5).

## 3. Última configuración

Si $v=0$ y solo quedan triples fuera de $A$, (9) excluye dobles fuera de $P$.
Las otras rectas son las parejas entre los dos conjuntos exteriores.
En las tres últimas filas, las longitudes son
$$
       \min(k,k+z-1),\quad\min(k,k+z-2),\quad\min(k,k+z-3).
$$
Al descontar $l$ columnas completas quedan precisamente los sobrantes del §4.4.
No se marca la celda inferior de índice $l$.
La única posible marca inferior adicional tiene índice $l+1$ para $z=0,1$.
Sus residuos módulo tres son uno y dos respectivamente.
Esto protege la fila anterior.
La cuenta acumulada da
$$
 T=Us-[z=0],\quad D=Us+z-3,\quad J=Us-2[z=0]-[z=1].
$$

## 4. Control y segunda vuelta

Ejecute `python3 revision_triples_colineales_dos_caidas/prueba.py`.
Consulte [el registro](revision_triples_colineales_dos_caidas/prueba.log).

- Se ensayaron 1500 geometrías pequeñas con triples colineales.
  En 1245 se cumplió además el presupuesto.
- Se calcularon por sombras en tres variables los 3696 coeficientes de 96 tableros.
  Se compararon con los del numerador obtenido de las incidencias.
  Los 96 tableros contienen en total 9552 marcas.
- Se revisaron por separado las franjas de restitución y reservas de filas.
  También se comprobaron varias desigualdades en sus umbrales.

El control no sustituye la prueba para parámetros arbitrariamente grandes.
En la segunda vuelta revisé el código del autor y repetí ambos controles.
Los dos registros coincidieron con las ejecuciones.
No encontré otras objeciones.
La conclusión sigue sujeta a revisión humana.
