# Agregar suficientes puntos genéricos de peso uno

**Teorema.** Fijemos una matroide finita ponderada de rango tres.
Para todo entero suficientemente grande $r$, agreguemos sucesivamente $r$ puntos genéricos unitarios.
Entonces el vector $h$ del dual es una O-sucesión pura.
Los pesos originales son enteros positivos arbitrarios.

Cada punto nuevo evita todas las rectas presentes al incorporarlo.
Siempre existe esta extensión libre como matroide abstracta.
En una representación sobre un cuerpo infinito también se realiza geométricamente.
El resultado concierne a las ampliaciones. La matroide original sigue pudiendo carecer de certificado conocido.

## Pérdidas necesarias

La simplificación original tiene puntos $p$, pesos $a_p$ y rectas $L$.
Escribamos $d_p$ para sus grados de incidencia y $w_L$ para las masas lineales.
Sean $n=\sum a_p$, $W=n+r$, $d=W-3$ y $K=\max_Lw_L$.
Para un entero $m$, definimos $T_m(j)=\binom{m-1-j}{2}$ cuando $m\ge j+3$.
En los demás casos vale cero.

La cantidad necesaria de ausencias del simplex en grado $d-j$ vale

$$
\sum_L T_{w_L}(j)+
\sum_{p:a_p\ge2}\{rT_{a_p+1}(j)-(r+d_p-1)T_{a_p}(j)\}.                 \tag{1}
$$

Justificamos la fórmula. Sea $S$ un subconjunto de elementos de la ampliación.
Su complemento es independiente en el dual exactamente cuando $S$ genera.
Cada complemento independiente aporta $y^{W-|S|}(1-y)^{|S|-3}$.
Así el numerador de $h$ con denominador $(1-y)^3$ suma
$y^{W-|S|}(1-y)^{|S|}$ sobre los conjuntos generadores.
Todos los subconjuntos aportan uno por el binomio.
Los subconjuntos contenidos en una recta de masa $m$ aportan $y^{W-m}$.
Un soporte puntual no vacío fue descontado una vez por cada recta incidente.
Por eso se repone $d_p+r-1$ veces para cada punto antiguo.
Los soportes nuevos puntuales y el vacío sólo afectan grados superiores a $d$.
Las rectas nuevas tienen masa dos, o contienen un punto antiguo y uno nuevo.
Esta última pareja pesa $a_p+1$.
Dividir por $(1-y)^3$ hasta grado $d$ da (1).

## Grafos de generadores

Truncamos los monomios en tres variables al grado $d$.
Un generador prohibido de grado $W-m$ elimina $T_m(j)$ monomios del grado $d-j$.
Cada recta original de masa $m\ge3$ recibe uno de estos generadores.
Para cada punto de peso $a\ge2$ armamos otro conjunto de generadores.
Todos sus grados valen $D=d-a+2$. Usamos la red
$$
(x,y,z)=(x,y,D-x-y),\qquad x,y\in\mathbb Z.
$$
Los pasos unitarios del grafo tienen forma $e_i-e_j$.

Tomemos $f=d_p$ y $m=8(K+1)$ como escala geométrica.
En coordenadas $(x,y)$ construimos un hexágono desde $(0,0)$.
Sus seis pasos sucesivos tienen estas direcciones y longitudes.

| Dirección | Longitud |
|---|---:|
| $(1,0)$ | $L$ |
| $(0,1)$ | $m$ |
| $(-1,1)$ | $m$ |
| $(-1,0)$ | $L$ |
| $(0,-1)$ | $m$ |
| $(1,-1)$ | $m$ |

Usamos todas las posiciones enteras sobre esos lados.
Trasladamos este hexágono por $j(-m,2m)$ para $0\le j<f$.
Cada copia nueva comparte exactamente un lado horizontal completo con su antecesora.
El grafo tiene $V=(f+1)L+4fm-f+1$ vértices y $V+f-1$ aristas.
La primera cuenta resta los $L+1$ vértices de cada junta.
La segunda suma los perímetros y resta las $L$ aristas compartidas.

Elegimos el mayor múltiplo $L$ de $m$ para el cual $V\le r$.
Exigimos $L\ge m$; abajo damos una cota suficiente.
Añadimos $r-V$ pasos $(0,-1)$ desde $(0,0)$.
La cola ocupa menos de $(f+1)m$ lugares debajo del grafo.
Ahora hay exactamente $r$ vértices y $r+f-1$ aristas, para ambas paridades de $r$.

## Separación

Trasladamos cada grafo hasta dejar su abscisa mínima en cero.
Su ancho es a lo sumo $L+fm\le r/2+fm$.
Su altura es a lo sumo $(3f+1)m$.
Colocamos los grafos en franjas consecutivas de ordenadas no negativas.
Entre dos franjas dejamos una distancia mínima de $4K+1$.
Los generadores de rectas antiguas ocupan franjas individuales de altura cero.
Usamos abscisa cero y la misma separación para estos generadores.

Sea $b$ la cantidad de rectas originales y $s$ la cantidad de puntos pesados.
Sirve cualquier
$$
r\ge 2\left[m\left(4+\sum_{a_p\ge2}(4d_p+4)\right)
                +(4K+1)(b+s+3)\right].
$$
En efecto, esta desigualdad garantiza $L\ge m$ para cada grafo.
Además, cada ordenada satisface
$y\le m\sum_{a_p\ge2}(3d_p+1)+(4K+1)(b+s)$.
Las dos cotas garantizan $x+y\le r$ en todos los generadores.
Su grado es al menos $r$, pues $a_p+1\le n$ y $w_L\le n$.
Por consiguiente también $z\ge0$.

Consideremos un monomio $v$ de grado hasta $d$.
Los generadores que dividen $v$ tienen cada coordenada entre $v_i-K$ y $v_i$.
Para divisores de $v+e_i$ con $|v|<d$, alcanza el intervalo $[v_i-K,v_i+1]$.
Esto usa que los generadores tienen grado al menos $d-K+3$.
Por separación, semejantes generadores pertenecen a una misma franja.

Dentro de un grafo, sólo vemos segmentos incidentes a un mismo vértice grueso.
Para justificarlo, subdividamos sus lados en aristas de la triangulación de paso $m$.
Prolonguemos el último segmento de la cola hasta completar una arista gruesa.
Dos aristas gruesas sin extremo común distan al menos $m/\sqrt2$ en el plano $(x,y)$.
Esto se verifica en la triangulación cuadrada con diagonales de dirección $(-1,1)$.
En efecto, dos aristas paralelas distintas quedan separadas por al menos esa distancia.
Para aristas no paralelas y disjuntas, el mínimo se alcanza en algún extremo.
La distancia desde un vértice hasta una recta ajena también alcanza ese mínimo.
Si el vértice está sobre su prolongación, dista al menos $m$ del segmento.
La proyección de los generadores candidatos tiene diámetro a lo sumo $\sqrt2(K+1)$.
Así, las aristas gruesas que contienen candidatos son incidentes dos a dos.
Tres aristas incidentes dos a dos forman una estrella o un triángulo.
El grafo grueso no contiene triángulos: la cola es externa y sus ciclos rodean hexágonos.
Por ejemplo, cada ciclo separa el interior completo de al menos un hexágono original.
Cada hexágono original contiene por lo menos seis triángulos de la triangulación gruesa.
Una terna de aristas gruesas no puede rodearlo.

En consecuencia, los candidatos pertenecen a un tramo recto o a ramas desde un centro $c$.
Cuando sólo vemos un tramo, podemos tomar su extremo como centro.
Cada rama tiene un único índice de coordenada decreciente.
Las ramas incidentes en $c$ decrecen coordenadas distintas.
Esto se comprueba con las seis direcciones; las juntas tienen tres direcciones alternadas.
Los vértices insertados en un lado tienen únicamente dos direcciones opuestas.
El extremo prolongado artificialmente no se requiere como centro cuando sólo vemos la cola.

## Contar y prolongar

Los vértices generadores que dividen un monomio forman un subárbol si son no vacíos.
Sobre un tramo recto, los vértices divisores son consecutivos.
Si hay divisores en ramas diferentes, su máximo coordenado domina al centro.
En efecto, cada rama disminuye una coordenada distinta y mantiene o aumenta las otras.
El centro divide entonces al monomio.
También dividen todos los vértices intermedios hacia cada divisor.
La conectividad y ausencia local de ciclos prueban la afirmación.

Por tanto, cada monomio prohibido aporta exactamente uno a vértices divisores menos aristas divisoras.
Una arista divide cuando ambos extremos dividen.
El mínimo común múltiplo de sus extremos tiene grado $D+1$.
Sumando en cada grado, el grafo aporta exactamente
$$ rT_{a+1}(j)-(r+f-1)T_a(j). $$
Las franjas disjuntas y los generadores individuales completan (1).

Falta probar pureza del complemento truncado.
Sea $v$ permitido con $|v|<d$.
Si sus tres sucesores estuviesen prohibidos, sus divisores generadores ocuparían la misma franja.
Con un generador individual, alguna coordenada de éste excede la correspondiente de $v$.
Aumentar otra coordenada mantiene esa deficiencia.
Para un grafo tomemos la estrella local anterior.
Su centro es un generador verdadero y no divide a $v$.
Si $v$ tiene dos o más coordenadas inferiores al centro, aumentemos una coordenada apropiada.
Podemos dejar al menos dos deficiencias sin tocar.
Cada rama disminuye una sola coordenada; ningún generador divide ese sucesor.

Si hay una única deficiencia, aumentemos otra coordenada.
Sólo una rama podría subsanar la deficiencia, pues los índices decrecientes son distintos.
Si esa rama existe, elijamos su coordenada constante.
Esa coordenada ya vale al menos la coordenada central.
Aumentarla tampoco puede habilitar un divisor de esa rama.
En ausencia de tal rama, cualquier otra coordenada sirve.
Siempre obtenemos un sucesor permitido.
Esto también incluye $a=2$, cuando sólo faltan monomios en el grado superior.
Por inducción, todo monomio permitido divide uno permitido de grado $d$.
El complemento es un ideal de orden puro con el histograma requerido. □

Los lazos del espacio de rango tres pueden retirarse al comienzo.
Al restaurarlos, su dual gana coloops, cuyo factor en el polinomio $h$ vale uno.
Un coloop del espacio inicial deja de serlo tras agregar el primer punto genérico.

## Control

El [programa](panales_genericos.py) reconstruye rectas mediante determinantes racionales.
Calcula las pérdidas explícitas en cada grado.
También obtiene las pérdidas por erosión desde el grado superior.
Ambos conjuntos deben coincidir, monomio por monomio. [Registro](panales_genericos.log).

El control principal verificó 6.383.644 monomios prohibidos en 45 núcleos racionales.
Incluyó 85 clases dobles y 21 núcleos con multiplicidades ausentes.
La [auditoría independiente](../geometry/rev_panales_genericos.py) examinó 48 panales sobre dieciséis núcleos racionales.
Contrastó 351.730 vecindades de divisores y 520.796 padres fronterizos. [Registro](../geometry/rev_panales_genericos.log).
