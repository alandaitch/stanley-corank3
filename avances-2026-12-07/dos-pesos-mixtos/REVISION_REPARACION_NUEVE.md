# Revisión independiente de los pivotes de una terna

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** La reparación sirve para el ejemplo de nueve puntos. El criterio de unión vale con cualquier cantidad de pivotes de este tipo.

## Probado. Unión de los pisos

Usamos las hipótesis de COLUMNAS_RAYOS, con $n\ge4$. Elegimos varios centros en $T$.
Cada uno tiene exactamente un rayo de tamaño tres y los demás rayos son unitarios.
Quedan al menos dos puntos en $T$ después de borrarlos. Llamemos $D$ a la suma de los pesos de esos puntos.

Supongamos que el núcleo ya admite una realización pura.
Su pared en $z=0$ es una escalera de masa $M=D+(n-1)w$.
Esto ocurre en particular si el núcleo se realiza por una tabla de §2 de COLUMNAS_RAYOS.
Basta que la primera parte de la escalera sea al menos $2w$ y la última al menos $D-w$.

En efecto, durante los borrados sucesivos quedan dos puntos de $T$ y un exterior. Se conserva el rango tres.
Si al borrar el centro actual quedan en $T$ puntos de masa total $D_i$, las partes de su contracción admiten el orden
$$
  (3w,\underbrace{w,\ldots,w}_{n-3},D_i).
$$
Los cortes propios son $3w,4w,\ldots,nw$ en cada paso.
Las masas $nw+D_i$ disminuyen. Por eso la escalera siguiente está contenida en la anterior.
Al reinsertar un centro mediante W1, la pared nueva es exactamente la escalera de su contracción.
Solo queda comprobar la primera inserción, que corresponde al último borrado.

Para cada corte propio $b$ del núcleo, su esquina $(b-1,M-b-1)$ queda dentro de la contracción de masa $M+w$ si y solo si algún corte $jw$ satisface $b\le jw\le b+w$.
La unión de los intervalos $[(j-1)w,jw]$ para $3\le j\le n$ es $[2w,nw]$.
Por tanto la inclusión equivale a que la primera parte mida al menos $2w$ y la última al menos $M-nw=D-w$.
Esto da la equivalencia para ese orden si hay al menos un pivote. Si no hay pivotes, basta la realización del núcleo.
El Teorema W1 de RESULTADO_8, §1, conserva la serie y la pureza en cada inserción. Los pesos de los centros reinsertados pueden ser cualesquiera enteros positivos.

## Probado. Tabla del núcleo del ejemplo

En el ejemplo, los rayos de $A$ son $12,34,56,78$, los de $B$ son $146,25,38$ y los de $C$ son $135,247$. Solo se anotan los rayos no unitarios.
Al quitar los cinco centros de las ternas $179,239,268,367,458$, estas quedan como rectas enteramente exteriores.
Las otras rectas puras son $18,49,57,59,69,89$.

Las columnas se leen en orden de filas $1,\ldots,8$. La fila cero es nula.
Usamos $B=00001112$, dos columnas de base nula $00121221,00001122$, $A=01111000$, seis columnas de base nula con un solo uno en filas $6,1,2,3,4,8$ respectivamente y $C=00001122$.
Las columnas de centros dan exactamente los aumentos pedidos.
Las de base nula reúnen cinco doses y once unos. Son las contribuciones de cinco ternas y seis pares.
La redistribución aquí usa la fórmula de serie de COLUMNAS_RAYOS, §2.
Se conserva el multiconjunto global de partes positivas. Cada fila mantiene al menos tres partes de base positiva.
Una redistribución arbitraria solo sirve si también se conservan las sumas de fila y se cumple (P).

Estas son las diferencias de sumas prefijas entre filas consecutivas, de izquierda a derecha.

```
1  00000111111
2  00011011111
3  01111101111
4  01111110111
5  10111111001
6  01101111111
7  00110000001
8  10000000011
```

Todas cumplen (P). La última cifra de cada línea es uno, así que la fila $r$ suma $r$.
Los extremos en $r=8$ son $2w+a_B$ y $2w+a_C$.
Como $D=a_A+a_B+a_C$, basta que $a_A+a_B\le 3w$.
También se puede intercambiar $x,y$ en todo el núcleo. Así basta $a_A+\min(a_B,a_C)\le3w$.
Para los pesos del ejemplo se cumple la primera condición. El argumento no resuelve todos los casos de nueve puntos.

## Comprobado por separado

El [programa](segmentos/revision_reparacion_nueve.py) usa $w=9$ y los pesos $1,\ldots,8$ en el orden indicado.
Verificó los 136 pares del ejemplo y comparó las 43 partes positivas del núcleo con borrados reales.
Comprobó las contracciones y las inclusiones de los 120 órdenes de los cinco centros.
Para el orden de pesos $8,7,6,5,4$ construyó los 194 724 monomios.
Comprobó el cierre por decrementos y los 69 maximales de grado 114.
La función de Hilbert coincidió en todos los grados con el vector calculado por conteo de complementos generadores a partir de las masas de rectas y puntos.
