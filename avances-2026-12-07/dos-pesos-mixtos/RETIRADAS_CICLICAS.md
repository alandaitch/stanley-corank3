# Retiradas cíclicas y balance exacto de tres paredes

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Datos y resultado candidato a mano

Partimos de [Tres paredes](../../continuacion-ponderada/raiz/PAREDES_PONDERADAS.md) y del [pegado cúbico](../../continuacion-ponderada/raiz/CUBO.md).
Sea $N$ una geometría de rango tres con pesos enteros positivos.
Elija tres centros independientes, de índices $0,1,2$ y pesos $a_0,a_1,a_2$.
Los demás puntos forman un núcleo $Q$ de rango tres y masa $W$.
Sea $n=W+a_0+a_1+a_2$.
Fije un certificado $I$ del núcleo en tres ejes.
Cada centro $i$ corresponde al eje $i$.

Agrupe los puntos de $Q$ por sus rectas con el centro $i$.
Sea $M_i$ la lista de masas de esos grupos.
Para cada pareja $ij$, denote por $g_{ij}$ la masa del núcleo sobre su recta.
Puede ser cero.
La construcción anterior usa escaleras con las listas $M_i$ e intervalos de longitudes $W-g_{ij}$.

Permitimos otras listas, paredes impuras y cambios simultáneos en las longitudes de los intervalos.
Se caracterizan exactamente las posibilidades para $I$ fijo dentro del modelo siguiente.

- El §2 comprueba inclusiones y pureza.
- El §3 caracteriza todos los cambios de perfiles que conservan la serie total.
- El §4 permite retirar pesos sin exigir un orden de centros.
  Para paredes puras, equivale a conservar la serie por separado en cada lista ampliada.
- El §5 describe las compensaciones entre esas listas con dos parámetros polinómicos enteros.
- El §6 requiere retiradas cíclicas dentro de la regla del §4, con núcleo fijado.

## 2. Geometría del pegado

Sea $E_i$ la proyección de $I$ en el plano de los otros dos ejes.
Para cada $i$ elija un ideal de orden plano $A_i$ que contenga $E_i$.
Su grado máximo será a lo sumo $W-2$.
Elija masas enteras de arista $0\le h_{ij}=h_{ji}<W$.
Usaremos el intervalo $[0,W-h_{ij})$ sobre el eje restante $k$.

Para un exponente $u$ tome $S=\{i:u_i<a_i\}$.
En las coordenadas libres $j\notin S$ reste $a_j$.
Exija que el vector resultante esté en el diagrama indicado.

| $S$ | Diagrama |
|---|---|
| Vacío | $I$ |
| $\{i\}$ | $A_i$ |
| $\{i,j\}$ | Intervalo de $ij$ |
| Los tres | Único punto en dimensión cero |

Para $i\ne j$ sea $W-c_{ij}$ la longitud de $A_i$ sobre el eje restante $k$.
Es también la longitud de su proyección sobre ese eje.
En efecto, podemos anular la otra coordenada por cierre del ideal plano.
El conjunto construido es un ideal puro de grado $n-3$ exactamente bajo estas condiciones.

1. Cada maximal de $A_i$ de grado inferior a $W-2$ pertenece a $E_i$.
2. Se tiene $h_{ij}\le\min(c_{ij},c_{ji})$, con igualdad obligatoria cuando $h_{ij}>0$.

**Prueba.**
El cierre exige las inclusiones al bajar por cada umbral.
Son las inclusiones de las proyecciones y las desigualdades de la condición 2.
Ambas bastan por el mismo argumento.
Un candidato maximal alcanza $a_i-1$ en cada coordenada baja.
Además alcanza un maximal del diagrama respectivo.
Los del núcleo ya tienen grado $n-3$.
En una pared, los inferiores deben poder subir al núcleo.
Eso equivale a la condición 1, pues el núcleo está cerrado por divisores.
En un intervalo el extremo candidato tiene grado $n-3-h_{ij}$.
Si falta grado, debe alcanzar alguna de las dos paredes adyacentes.
Esto equivale a la igualdad indicada.
Los tres intervalos son no vacíos y permiten salir de la región central.
Así se obtiene también la suficiencia. $\square$

Para enumerar $A_i$, agregue a $E_i$ los divisores de cualquier selección en grado $W-2$.
Se obtienen exactamente las opciones de la condición 1.

## 3. Balance polinómico

Use $R_b(X)=1+X+\cdots+X^{b-1}$ y $R_0(X)=0$.
Oriente cada pared por sus dos ejes en orden creciente de índice.
Sea $H_i(l)$ la altura de $A_i$ en la columna $l$.
Defina sus defectos y su polinomio por
$$
        \delta_{i,l}=W-1-l-H_i(l),\qquad
        P_i(X)=\sum_{l=0}^{W-1}X^{\delta_{i,l}} .
$$
Los defectos son no negativos.
En una escalera pura de partes $m>0$ de suma $W$, cada parte aporta $R_m(X)$.
En efecto, sus defectos consecutivos son $m-1,\ldots,0$.
La lista puede incluir la última parte de altura cero.
Para las masas reales escriba $P_i^0=\sum_{m\in M_i}R_m$.

**Criterio exacto.**
La igualdad de series con la requerida por $N$ equivale a
$$
 \sum_i R_{a_i}P_i+\sum_{i<j} R_{a_i}R_{a_j}X^{h_{ij}}
 =
 \sum_i R_{a_i}P_i^0+\sum_{i<j} R_{a_i}R_{a_j}X^{g_{ij}}.              \tag{1}
$$
No se pide una interpretación geométrica de las nuevas masas.

**Prueba.**
En la serie por grado use $t$ y ponga $X=t^{-1}$.
Sumando por columnas, incluso vacías, se obtiene
$$
 (1-t)^2 H_{A_i}(t)=1-t^W-t^W(X-1)P_i(X).
$$
El pegado cúbico da la serie deseada usando los perfiles y las aristas reales.
Es una identidad por soportes generadores.
No requiere que esos diagramas reales ya satisfagan las condiciones geométricas.

Al cambiar la pared $i$ su serie se multiplica por $t^{n-W-a_i}R_{a_i}(t)$.
Al cambiar el intervalo $ij$ su serie se multiplica por $t^{n-W-a_i-a_j}R_{a_i}(t)R_{a_j}(t)$.
El intervalo tiene serie $(1-t^W X^{h_{ij}})/(1-t)$.
El núcleo y la región con tres coordenadas bajas no cambian.
Por tanto la diferencia de series es la diferencia de (1) multiplicada por
$$
                        -t^n\frac{(X-1)^2}{(1-t)^3}.
$$
Esto prueba la equivalencia. $\square$

## 4. Retiradas en las paredes

Oriente arbitrariamente cada una de las tres aristas.
En la lista $M_i$ incluya también los centros $j$ con $i\to j$.
Esto significa agregar cada centro al grupo de su propia recta con $i$.
Si ese grupo no existía, créelo.
Los centros salientes usan rectas diferentes por independencia.
Llame $M_i^+$ a la lista ampliada.

De cada lista ampliada retire los pesos $a_j$ de sus centros salientes.
Al retirar $a_j$ puede elegir **cualquier parte actual** $m\ge a_j$.
Reemplace esa parte por $m-a_j$, omitiéndola si resulta cero.
Fije como masa de arista $h_{ij}=m-a_j$.
Una parte grande puede proporcionar dos retiradas sucesivas.
No se exige que los pesos retirados correspondan a puntos de la parte elegida.

Use cualquier orden de las partes finales para construir las escaleras.
Si se verifican las condiciones del §2, se obtiene el certificado buscado.
Se permite elegir un ciclo dirigido y hacer una retirada por pared.

**Exactitud local.**
Ponga
$$
 Z_i^0=\sum_{m\in M_i^+}R_m=P_i^0+\sum_{i\to j}X^{g_{ij}}R_{a_j},
 \qquad
 Z_i=P_i+\sum_{i\to j}X^{h_{ij}}R_{a_j}.
$$
Entonces (1) equivale a $\sum_i R_{a_i}(Z_i-Z_i^0)=0$.
Una retirada conserva $Z_i$ porque
$$
                    R_m=R_{m-a_j}+X^{m-a_j}R_{a_j}.
$$
Esto prueba la suficiencia.

Recíprocamente, suponga paredes puras y $Z_i=Z_i^0$ para cada $i$.
Escriba $M'_i$ para las listas finales de esas paredes.
En efecto, toda pared pura de grado $W-2$ es una escalera de partes positivas.
Sus esquinas tienen anchos $(b,W-b)$, con cortes propios $b$.
Agregue los extremos $0,W$ y tome las diferencias sucesivas.

Para cada $i$ dibuje una flecha por $i\to j$, de $h_{ij}+a_j$ a $h_{ij}$.
En cada masa $v>0$, la igualdad de polinomios da
$$
 \#_{M'_i}(v)=\#_{M_i^+}(v)
      +\#\{\text{flechas que llegan a }v\}
      -\#\{\text{flechas que salen de }v\}.
$$
Basta multiplicar por $1-X$ y comparar el coeficiente de $X^v$.
Procese las flechas por masa inicial decreciente.
Al procesar $v$ ya llegaron todas sus entradas.
La igualdad asegura copias suficientes para todas las salidas.
El cero no tiene salidas.
Así se realizan exactamente las listas finales y las masas de arista indicadas. $\square$

## 5. Todas las compensaciones entre paredes

Elija una orientación como en el §4.
Las diferencias $Z_i-Z_i^0$ se anulan en $X=1$ porque las masas coinciden.
Ponga $Y_i=(Z_i-Z_i^0)/(X-1)$.
Se permiten aquí todas las paredes del §2.
Escriba $b=\gcd(a_0,a_1)$, $c=\gcd(b,a_2)$.
Elija $U,V\in\mathbb Z[X]$ tales que
$$
                    UR_{a_0}+VR_{a_1}=R_b.
$$
Sirve el algoritmo de Euclides, pues $R_m-X^{m-k}R_k=R_{m-k}$ para $m\ge k$.

El criterio (1) equivale a que existan $L,M\in\mathbb Z[X]$ con
$$
 (Y_0,Y_1,Y_2)
 = L\left(\frac{R_{a_1}}{R_b},-\frac{R_{a_0}}{R_b},0\right)
 + M\left(-\frac{UR_{a_2}}{R_c},-\frac{VR_{a_2}}{R_c},\frac{R_b}{R_c}\right).    \tag{2}
$$
Todos los cocientes indicados son polinomios enteros.
La fórmula solo caracteriza el balance.
Las paredes construidas deben seguir cumpliendo el §2 y tener los perfiles usados.

**Prueba.**
Ambos vectores anulan el producto escalar con $(R_{a_0},R_{a_1},R_{a_2})$.
Recíprocamente, (1) da $R_b\mid R_{a_2}Y_2$.
Tras dividir por $R_c$, los factores $R_b/R_c$ y $R_{a_2}/R_c$ son coprimos.
La misma identidad de Euclides da una combinación entera igual a uno.
Por tanto $R_b/R_c$ divide $Y_2$.
Tome como $M$ el cociente.
Reste el segundo sumando de (2).
Queda una relación entre los dos primeros polinomios.
Tras dividir ambos por $R_b$, son coprimos por el mismo argumento.
Esto da exactamente el primer sumando. $\square$

**Límite para pesos separados.**
Suponga que cualesquiera dos subconjuntos distintos de centros tienen masas separadas por más de $W$.
Entonces (1) exige $h_{ij}=g_{ij}$ y $P_i=P_i^0$.
Multiplique la diferencia de (1) por $(X-1)^2$.
Los términos se agrupan por potencias $X^{a(S)}$, con $a(S)$ la masa del subconjunto $S$.
Cada coeficiente polinómico tiene grado a lo sumo $W$.
Los intervalos de exponentes son disjuntos.
En la potencia correspondiente a $ij$ queda $X^{h_{ij}}-X^{g_{ij}}$, necesariamente cero.
Anuladas las diferencias de aristas, el coeficiente de $i$ da $(X-1)(P_i-P_i^0)=0$.
Esto prueba la afirmación.
No se deduce que toda pared deba ser pura.

## 6. Una separación con núcleo fijo

Tome los centros $0,1,2$ de pesos $3,1,2$.
El núcleo consta de $3,4,5,6$ de pesos $1,2,3,4$.
Las rectas de tres o más puntos son
$$
                        0234,\qquad 056,\qquad 126,\qquad 145.
$$
Ninguna pareja se repite.
Complete con las parejas ordinarias.

El núcleo es uniforme de rango tres sobre cuatro puntos ponderados.
Fije las tres cajas de anchos
$$
                 (1,8,1),\qquad(2,6,2),\qquad(3,3,4).
$$
Los anchos suman diez por caja.
Por divisibilidad dan la serie
$$
                   1+3t+6t^2+9t^3+11t^4+10t^5+7t^6+3t^7 .
$$
Las masas reales de las aristas $01,02,12$ son $0,3,4$.
Las listas reales de las paredes son $(3,7),(1,4,5),(3,3,4)$.

Oriente $0\to1\to2\to0$.
Las listas ampliadas son $(1,3,7),(1,5,6),(3,4,6)$.
Retire respectivamente $1,2,3$ de las partes $7,5,4$.
Todas las paredes quedan con las masas $1,3,6$.
Las aristas $01,02,12$ pasan a masas $6,1,3$.
Tome las paredes ordenadas
$$
                    (6,3,1),\qquad(6,1,3),\qquad(1,3,6).
$$
Cada proyección cabe en la pared correspondiente.
Los pares de extremos son $(6,6),(1,1),(3,6)$.
Sus mínimos son las masas de arista indicadas.
Los §§2 y 4 prueban a mano que el pegado funciona.

**Separación asistida por cómputo.**
Para este núcleo fijo, ninguna orientación sin ciclos permite el pegado del §4.
Se admiten ambas retiradas en cualquier orden cuando salen dos aristas de una pared.
Se permiten todas las permutaciones de ejes y de las partes finales.
Esto incluye el intento con las paredes y las aristas reales.
No excluye otros certificados del núcleo ni otras construcciones para la geometría.

## 7. Control

El [programa](control_retiradas_ciclicas.py) genera el [registro](retiradas_ciclicas.log).
Usé Python 3.12 con aserciones.

**Equivalencia local.**
Para $2\le W\le7$ ensayé entre cero y dos salidas.
Cada peso retirado fue de uno a tres.
Recorrí las particiones enteras iniciales y finales de sus respectivas masas.
Las masas de arista probadas van de cero a $W-1$.
Para cada lista ampliada comparé los resultados de todas las retiradas con el balance local.
Se probaron 13549 combinaciones de masa, pesos salientes, lista final y aristas.
En 3973 combinaciones hubo una lista inicial equilibrada.
La lista inicial, si existe, es única como multiconjunto.
Las multiplicidades de sus partes se recuperan por diferencias de los coeficientes de $Z_i^0$.

**Paredes impuras.**
Con tres exteriores unitarios $3,4,5$, tomé las ternas $034,145,235$.
Las restantes rectas tienen dos puntos.
El núcleo es una caja unitaria.
Cada pared suma a su proyección cualquier subconjunto de las dos posiciones de grado uno.
Para cada pareja tomé las dos opciones del §2.
Contrasté (1) con la serie por subconjuntos generadores.
En los casos correctos verifiqué además el cierre y la pureza directamente.
La última columna exige algún maximal inferior en una pared.

| Pesos de centros | Casos | Correctos | Con inferior |
|---|---:|---:|---:|
| $(1,1,1)$ | 512 | 81 | 21 |
| $(1,2,3)$ | 512 | 18 | 0 |
| $(2,4,6)$ | 512 | 8 | 0 |
| $(4,8,16)$ | 512 | 8 | 0 |

**Separación del §6.**
Para cada orientación enumeré ambas secuencias posibles donde salen dos aristas.
Identifiqué los resultados con iguales listas finales desordenadas e iguales masas de arista.
Enumeré las ordenaciones distintas de las tres listas.
Verifiqué la condición de extremos del §2.
Luego ensayé las seis permutaciones de ejes del núcleo.
En cada éxito verifiqué directamente el pegado y comparé la serie por soportes generadores.

Los bits indican las aristas $01,02,12$, en ese orden.
Cero representa la orientación hacia el índice mayor.
La columna de extremos precede a la elección de permutación de ejes.
La última columna cuenta ordenaciones con permutación que superaron todas las pruebas.

| Bits | Resultados | Ordenaciones | Con extremos | Éxitos |
|---|---:|---:|---:|---:|
| 000 | 14 | 1188 | 33 | 0 |
| 001 | 14 | 1782 | 33 | 0 |
| 010 | 18 | 1848 | 100 | 2 |
| 011 | 24 | 2772 | 70 | 0 |
| 100 | 16 | 738 | 66 | 0 |
| 101 | 12 | 1134 | 64 | 0 |
| 110 | 24 | 1804 | 174 | 0 |
| 111 | 24 | 2772 | 124 | 0 |

Solo $010$ y $101$ son orientaciones cíclicas.
No hubo éxito sin ciclo.
