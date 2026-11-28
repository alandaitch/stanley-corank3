# Nueve clases y una recta de cuatro

**Teorema.** Sea $N$ una matroide de rango tres, sin lazos.
Su simplificación tiene nueve puntos.
Supongamos que alguna recta contiene exactamente cuatro puntos simplificados.
Cada clase paralela puede tener cualquier cardinal positivo.
Entonces el $h$-vector de $N^*$ es una O-sucesión pura.

La demostración usa un catálogo finito, verificable mediante aritmética entera.
El certificado elige un orden de incorporación para cada cono de pesos.
La elección puede variar entre conos.

## 1. Identidad ponderada y construcción del ideal

Sea $P$ una matroide de rango $r$ sobre $V$ elementos.
Llamemos $H_P$ al polinomio $h$ de su dual.
Vale
$$
H_P(t)=\sum_{S\text{ genera }P} t^{V-|S|}(1-t)^{|S|-r}.
$$
En efecto, los complementos de conjuntos generadores son exactamente los independientes del dual.
La fórmula resulta de agrupar esos independientes por tamaño.

Incorporemos una clase paralela $q$ de cardinal $a$.
Escribamos $P'$ para el resultado y $P$ para la restricción anterior.
Cuando ambos rangos coinciden, separar los generadores según usen $q$ da
$$H_{P'}=t^a H_P+[a]_t H_{P'/q},\qquad
[a]_t=1+\cdots+t^{a-1}.$$
La contracción elimina las copias restantes de $q$.
Sin $q$, todos los elementos incorporados quedan en el complemento.
Con $j\ge1$ copias, los demás elementos deben generar la contracción.
Su factor conjunto es
$$\sum_{j=1}^a\binom aj t^{a-j}(1-t)^{j-1}=[a]_t.$$
Si el rango aumenta, sólo aparece el segundo término.

Una contracción de rango dos agrupa las clases por las rectas que contienen $q$.
Ordenemos sus grupos, con masas $g_1,\ldots,g_m$ y suma $V$.
Sus cortes propios son $s_j=\sum_{i\le j}g_i$, para $1\le j<m$.
Cada corte produce una caja rectangular de anchos $(s_j,V-s_j)$.
Cada ancho cuenta posiciones desde cero.
La unión $E$ contiene los divisores de sus esquinas.
Todas las esquinas tienen grado $V-2$.

Su polinomio graduado coincide con $H_{P'/q}$.
En efecto, al multiplicarlo por $(1-t)^2$, resulta
$$1-\sum_{i=1}^m t^{V-g_i}+(m-1)t^V.$$
Para verlo, sumemos los rectángulos y restemos las intersecciones consecutivas.
La intersección entre rectángulos consecutivos tiene anchos $(s_j,V-s_{j+1})$.
El mismo numerador sale excluyendo los subconjuntos contenidos en un único grupo.
El conjunto vacío aparece en todos y requiere la corrección indicada.

La semilla consiste en al menos dos clases colineales.
El primer centro exterior eleva el rango a tres.
Su ideal es $E\times[0,a)$, por el caso de aumento de rango.
El intervalo significa los exponentes enteros $0,\ldots,a-1$.

Consideremos ahora dos incorporaciones sucesivas.
Llamemos $p$ al centro anterior y $q$ al nuevo.
Un corte anterior $c$ necesita un corte nuevo $b$ con
$$w(c)\le w(b)\le w(c)+w_p.$$
Aquí identificamos cada corte con el conjunto de clases comprendidas.
La anchura total aumenta exactamente en $w_p$ entre ambas contracciones.
Las dos desigualdades expresan la contención de ambas coordenadas de la esquina.
Por ello, todas las cajas anteriores caben en la nueva escalera.

Trasladamos el ideal anterior $w_q$ posiciones en la tercera coordenada.
Debajo agregamos $E_{\mathrm{nueva}}\times[0,w_q)$.
La proyección anterior estaba contenida en su escalera anterior, por inducción.
Las ventanas garantizan, entonces, el cierre por divisores.
Los máximos antiguos ganan grado $w_q$.
Las esquinas nuevas alcanzan ese mismo grado en el último piso incorporado.
Cada monomio pertenece a una caja que llega hasta ese grado.
La identidad anterior verifica el polinomio del ideal resultante.
Esto prueba que cualquier secuencia certificada realiza el $h$-vector buscado.

## 2. Enumeración exacta de las incidencias

Designemos una recta $A$ de cuatro clases.
Numeremos $0,\ldots,4$ los exteriores por peso decreciente, desempatando libremente.
Los índices $5,\ldots,8$ corresponden a $A$.
Una máscara representa un conjunto mediante la suma de sus respectivas potencias de dos.
Así, $A$ corresponde a 480.

Enumeramos las rectas exteriores con al menos tres puntos exteriores.
Elegimos subconjuntos de los cinco exteriores con intersecciones mutuas de tamaño máximo uno.
Cada pareja exterior todavía descubierta determina otro bloque de tamaño dos.
Estos bloques particionan las parejas de los cinco exteriores.

Cada bloque puede incorporar una clase de $A$, o ninguna.
Dos bloques con la misma clase de $A$ deben ser disjuntos en los exteriores.
Esta condición basta para que todas las rectas distintas se intersecten en hasta un punto.
Añadir los pares descubiertos completa un espacio lineal simple de rango tres.
En efecto, cada pareja de puntos pertenece ahora a una única recta.
Las ternas no colineales dan las bases de su matroide.
Para verificar intercambio, fijemos dos bases y quitamos un elemento de la primera.
La recta de los dos restantes no puede contener toda la segunda base.
Un elemento exterior de la segunda completa, entonces, el intercambio.

Ordenamos los bloques por tamaño decreciente y máscara creciente.
Numeramos las clases incidentes de $A$ según su primera aparición.
Completamos con las clases de $A$ sin incidencias exteriores múltiples.
Esta convención preserva todos los pesos independientes al renombrar las clases.
Cada geometría con una recta distinguida y orden exterior tiene un representante.

| Tamaños de los bloques exteriores largos | Representantes |
|---|---:|
| Ninguno | 4.246 |
| Una triple | 6.570 |
| Dos triples | 1.365 |
| Una cuádruple | 155 |
| Una quíntuple | 2 |
| **Total** | **12.338** |

## 3. Cobertura de los pesos

La desigualdad $w(U)\le w(V)$ es lineal en los pesos puntuales.
Fijemos un orden total decreciente de los nueve pesos.
Cada vector ordenado es suma no negativa de indicadores de prefijos de ese orden.
Los coeficientes son las diferencias entre pesos consecutivos, incluyendo la última diferencia con cero.
Por tanto basta verificar
$$|U\cap I|\le |V\cap I|$$
para cada prefijo $I$.
Para el orden parcial inicial usamos los cinco prefijos exteriores.
Añadimos también los cuatro indicadores individuales de $A$.
Estos nueve vectores generan el cono parcial por el mismo razonamiento.

Para una ventana antigua $c$, el certificado busca un corte nuevo $b$.
Exige simultáneamente
$$w(c)\le w(b)\le w(c\cup\{p\})$$
sobre los nueve vectores generadores.
El punto $p$ todavía no integraba $c$.
Un mismo $b$ debe satisfacer todas las desigualdades correspondientes.
Esta comprobación incluye automáticamente los empates de pesos.

El verificador también reconstruye cada contracción directamente desde las incidencias.
Comprueba la colinealidad inicial y exige al menos dos grupos por centro.
Las diferencias entre prefijos deben corresponder exactamente a todos los grupos reales.
Cada centro debe ser nuevo y las clases finales deben cubrir los nueve puntos.

En 12.023 representantes alcanza una pila sobre el cono parcial.
Para los otros 315 se recorren los $9!/5!=3.024$ órdenes totales compatibles.
En cada orden se valida alguna pila del representante correspondiente.
Los 952.560 conos residuales quedaron cubiertos.
El catálogo contiene 26.208 pilas, 156.981 contracciones y 356.906 ventanas.
Con las secciones anteriores, esto completa la prueba asistida del teorema.

## 4. Reproducción

El directorio contiene el catálogo comprimido determinísticamente y los programas fuente.
Para verificar el certificado provisto, ejecutar desde este directorio

```sh
python3 posiciones_cinco_exteriores.py
g++ -O3 -std=c++17 comprobar_recta_nueve.cpp -o /tmp/stanley-comprobar-recta-nueve
gzip -dc recta_nueve.cert.gz | /tmp/stanley-comprobar-recta-nueve incidencias_cinco_uniformes.dat incidencias_cinco_no_uniformes.dat
```

Conservar las aserciones de C++ durante la verificación.
Para regenerar también los testigos, ejecutar `bash reproducir_recta_nueve.sh`.
Los límites de búsqueda afectan únicamente el descubrimiento de candidatos.
El verificador comprueba directamente todos los testigos almacenados.

## 5. Enfoques que resultaron insuficientes

Exigir cinco incorporaciones exteriores, partiendo de $A$, dejó 317 representantes pendientes.
Permitir distintas semillas recobró dos mediante el cono parcial.
Cambiar el último eje recuperó más ejemplos, sin cubrir todas las incidencias.
Una búsqueda adaptativa por sumas resolvió doce casos uniformes difíciles.
Un revisor independiente verificó sus 2.971 pilas mediante desigualdades racionales exactas.
El certificado final usa solamente conteos enteros sobre los órdenes totales.

La clasificación establece un resultado para nueve clases.
El caso general ponderado de corrango tres sigue abierto.

## 6. Consecuencia para hasta nueve clases

**Corolario.** Sea $N$ de rango tres y sin lazos.
Si su simplificación tiene hasta nueve puntos, $H_N$ es una O-sucesión pura.

**Demostración.** Sea $h$ el tamaño máximo de una recta simplificada.
Si $h\ge5$, quedan a lo sumo cuatro puntos exteriores.
El mismo argumento sirve cuando $h=4$ y hay hasta ocho puntos totales.
Se aplican los teoremas de [cuatro exteriores](CUATRO_EXTERIORES.md)
y [hasta tres exteriores](MARCO_SIN_INTERIOR.md).

Si $h=4$ y hay nueve puntos, se aplica el teorema anterior.
Si $h\le3$, juntemos las clases de peso al menos dos.
Si hay hasta ocho, se aplica el [teorema de ocho pesos](../raiz/OCHO_PESOS_Y_FONDO.md).
Todas sus hipótesis geométricas valen porque $h\le3$.
El resto constituye el fondo unitario, posiblemente vacío.

Si las nueve clases pesan al menos dos, tomamos el fondo vacío.
Se aplica el [corolario de nueve excepcionales](../hall/NUEVE_OCHO_TRIPLES_Y_FONDO.md).
Su clasificación separa [hasta siete triples](../hall/NUEVE_CON_POCAS_TRIPLES.md), ocho y
[nueve triples](../hall/NUEVE_TRIPLES_NO_REGULARES.md).
Las [densidades restantes](../hall/NUEVE_CON_DIEZ_TRIPLES.md) abarcan diez, once y doce.
Doce es el máximo porque cada triple consume tres de 36 parejas.
Estas alternativas agotan todos los casos. □

## 7. Revisión independiente

Otra implementación reconstruyó cada espacio por cubrimiento de parejas exteriores.
Contó 270.956 sistemas con anclas rotuladas y reprodujo los 12.338 representantes.
Leyó desde cero los grupos, las 26.208 pilas y sus 356.906 ventanas.
Cubrió las 37.310.112 combinaciones de representante y orden total.
El control usa exclusivamente enteros.
[Programa independiente](../geometry/rev_nueve_colineales.cpp) y [registro](../geometry/rev_nueve_colineales.log).
