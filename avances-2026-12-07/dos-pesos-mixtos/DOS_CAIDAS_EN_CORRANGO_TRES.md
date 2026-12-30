# Dos caídas en corrango tres

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

**Teorema candidato asistido por cómputo.** Sea $M$ un matroide finito
de corrango tres. Quite sus colazos y llame $r$ al rango restante.
Sea $h$ el vector del complejo de independencia después de quitarlos
y ponga $h_i=0$ para $i<0$. Si
$$
                         h_{r-2}\ge h_{r-3},                         \tag{1}
$$
entonces $h$ es una O-sucesión pura.

En otras palabras, basta que haya a lo sumo dos descensos estrictos entre
coeficientes consecutivos. En efecto, por [Diferencias](DIFERENCIAS.md),
§2, después de la primera caída todas las diferencias son estrictamente
negativas. Para los rangos cero, uno y dos la condición se cumple con la
convención anterior. Al reponer colazos solo se agregan ceros finales,
que se omiten al escribir la sucesión.

Esta nota reúne las pruebas por familias. No se requiere representabilidad,
ni simplicidad, ni una cota en el rango, en el tamaño de las clases o en
el número de elementos. No se deduce el caso de tres o más caídas en
general. Los argumentos finitos y sus controles independientes se indican
en las notas enlazadas.

## 2. La división en casos

Sea $N$ el dual tras quitar los colazos. Es de rango tres sin lazos.
Escriba $a_p$ para la multiplicidad de cada punto $p$ en la simplificación,
$n=\sum a_p=r+3$ y $w_L=\sum_{p\in L} a_p$ para cada recta $L$, incluidas
las de dos puntos. Llamamos unitarios, dobles y triples a las clases de
peso uno, dos y tres. Sus cantidades son $u,b,t$.

1. Si existe un peso al menos cuatro, aplique
   [Cuadrados por rayos](CUADRADOS_RAYOS.md), §1.
   En efecto, si $r\ge2$, la fórmula (2) de Diferencias para $z=4$ muestra
   que (1) obliga a que toda recta que evita ese punto tenga masa a lo
   sumo cuatro. El argumento cubre cualquier multiplicidad del punto.
2. En lo que sigue todos los pesos son a lo sumo tres. Si $t=0$, aplique
   [Perfiles de cinco a ocho unitarios](PERFILES_DE_CINCO_A_OCHO.md),
   §1, cuyo enunciado reúne todas las cantidades de unitarios y dobles.
3. Si $t=1$ o $t=2$, use
   [Siete y ocho unitarios con triples](SIETE_Y_OCHO_CON_TRIPLES.md), §1.
   Su primer apartado incorpora también las otras cantidades de unitarios.
4. Si $t\ge3$ y todos los triples están en una recta, use
   [El tramo finito de los triples colineales](TRIPLES_COLINEALES_TRAMO_FINITO.md),
   §1. Su resultado reúne todas las masas exteriores y todos los números
   de dobles fuera de la recta.
5. Quedan los triples de rango tres. Si alguna recta deja a lo sumo cinco
   puntos fuera, sirve [Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).
   En adelante quedan al menos seis puntos fuera de cada recta.
   Para $n\le47$ se aplica
   [Triples de rango tres hasta masa 47](TRIPLES_DE_RANGO_TRES_HASTA_43.md).
   Para $n\ge48$ y $u\ge35$ se aplica
   [Filas con dos cortes](FILAS_CON_DOS_CORTES.md).
   Para $n\ge48$ y $u\le34$ se aplica
   [Tres cortes entre triples](TRES_CORTES_ENTRE_TRIPLES.md), pues
   $W=n-4\ge44$.

La primera rama solo puede aparecer con $n\ge6$. Para $n\le5$ también
se puede aplicar directamente el [Corolario D](../../avances-2026-11-30/diez-clases/RESULTADO.md).
La lista cubre todos los casos porque tres o más puntos distintos de una
geometría simple de rango tres tienen rango dos o tres. $\square$

### Qué se comprueba por cómputo

Los recorridos de parámetros usan en general condiciones **necesarias**
para que los datos provengan de una geometría. Una lista admitida por
ellos puede no ser realizable. Para esas listas se construye directamente
un ideal o se justifica otra reducción. No se afirma una enumeración
de todas las matroides de un tamaño dado.

En el último caso, para masa hasta 47, se examinan 2 047 910 listas.
Después de aplicar franjas, recuentos de parejas y nuevos órdenes quedan
340 vectores. Se comprueban los 7274 coeficientes en una
[tabla de maximales](maximales_triples_de_rango_tres_hasta_43.txt).
Para masa desde 48 con hasta 34 unitarios, el argumento usa cotas de
incidencias y tablas de intervalos para los dos descensos.
Cada nota distingue sus controles auxiliares de los cálculos que forman
parte de la prueba.

## 3. Cómo comprobar la hipótesis sin calcular el vector

Si $n\ge5$, por Diferencias, (1), la diferencia del lado izquierdo
menos el derecho de (1) es
$$
 \delta=n-4-\sum_L(w_L-4)_+ +\sum_p(f_p-1)(a_p-4)_+ ,                 \tag{2}
$$
donde $f_p$ es la cantidad de rectas por $p$. En particular, si los pesos
son a lo sumo tres, basta $\sum_L(w_L-4)_+\le n-4$. Si hay un punto
de peso al menos cuatro, se puede usar directamente el criterio de la
primera rama del §2.

## 4. Dos consecuencias para más descensos

**Diferencia en la escala común.** Sea $d$ un divisor positivo de todos
los pesos. Si $n\ge 5d$, basta
$$
                     h_{n-4d-1}\ge h_{n-4d-2}.                      \tag{3}
$$
En efecto, en (1) de Diferencias con $z=4d$ todos los términos son $d$
veces los de (2) para los pesos $a_p/d$. Se aplica el teorema a estos
pesos. Si $n<5d$, el total reducido es a lo sumo cuatro y no hace falta
(3).

Para recuperar los pesos originales, cada exponente $v$ del ideal se
reemplaza por todos los $dv+e$ con $e\in\{0,\ldots,d-1\}^3$, completando
con variables no utilizadas si hiciera falta. Se conserva el cierre por
divisores y los nuevos maximales son $dv+(d-1)\mathbf1$ para los antiguos
maximales $v$. En efecto el cociente por $d$ en cada coordenada identifica
el bloque. La serie pasa de $H(y)$ a $[d]_y^3 H(y^d)$ con
$[d]_y=1+y+\cdots+y^{d-1}$. El numerador de Diferencias, §2, confirma la
serie porque se multiplican por $d$ las masas, incluido el total, y se
conservan todas las incidencias.

**Dilatación con un centro libre.** Fije $p$ y suponga que $d$ divide
todos los pesos salvo posiblemente $a_p$. Si toda recta que evita $p$
tiene masa a lo sumo $4d$, el resultado vale para cualquier $a_p\ge1$.

Divida por $d$ los pesos exteriores y aplique Cuadrados por rayos.
Si al quitar $p$ queda rango dos, use la escalera de dos variables para
los pesos exteriores originales, que es la escalera reducida dilatada
por $d$, y tome su producto por una cadena de longitud $a_p$. En otro
caso esa nota da
marcas en la escalera de la contracción. Por
[Marcas](../../continuacion-ponderada/raiz/MARCAS.md), (2), equivalen
a un ideal puro para la eliminación cuya proyección cabe en la escalera.
Dilate ese ideal como en el párrafo anterior. La escalera de la contracción
se dilata por el mismo factor en los dos ejes, pues sus cortes son las
sumas parciales de las masas de los rayos. La inclusión de la proyección
se conserva. Marcas permite ahora reponer $p$ con su multiplicidad entera
original.

Por ejemplo, en un uniforme simple de rango tres con al menos cuatro
puntos, ponga $4d+1$ en un punto y $2d$ en los demás. El máximo común
divisor es uno. Cada recta que evita el primero pesa $4d$. Por Diferencias,
(2), para cada $z=2,\ldots,4d-1$ hay una caída estricta. Así esta familia
tiene al menos $4d-2$ caídas.

## 5. Control auxiliar

El [programa](control_dos_caidas_en_corrango_tres.py) contrasta las
fórmulas con el conteo por subconjuntos generadores y verifica ejemplos
de las dos dilataciones. El [registro](dos_caidas_en_corrango_tres.log)
sirve para reproducir esas comprobaciones. Este control no reemplaza los
programas de los resultados usados en el §2.
