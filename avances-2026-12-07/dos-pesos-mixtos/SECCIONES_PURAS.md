# Rigidez de las pilas virtuales en corrango tres

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Fije una matroide simple $N$ de rango tres con puntos $0,\ldots,s-1$.
Sustituya cada punto $p$ por $a_p\ge1$ copias paralelas.
Ponga $n=\sum_p a_p$.
Denote por $H$ la serie del vector $h$ del dual de la expansión.
Un certificado es un ideal de orden puro en tres variables con serie $H$.

Usamos las [pilas virtuales con espesores](../../avances-2026-11-28/estrategia/PROPUESTA.md), abreviadas PVE.
Permitimos espesores y partes enteras positivas arbitrarias.
Las PVE equivalen a certificados con secciones puras sobre un eje fijo.
La conjetura A pide una pila real anidada sobre un eje.

**Resultado candidato a mano.** Considere la condición
$$
 \sum_p c_pa_p=n,\qquad c_p\in\mathbb Z_{\ge0}
 \quad\Longrightarrow\quad c_p=1\quad\text{para todo }p.                 \tag{1}
$$
Con (1), toda PVE que certifica $H$ es una pila real.
Esto permite cancelaciones entre pisos sin restringir cuáles pueden ocurrir.

Para cada $N$ fija, las siguientes afirmaciones son equivalentes.

1. Para todos los pesos enteros positivos existe una pila real anidada.
2. Para todos los pesos enteros positivos existe una PVE que certifica $H$.
3. Para todos los pesos enteros positivos existe un certificado con secciones puras sobre algún eje.

La implicación hacia pilas reales tiene una reducción explícita.
Dado $a$, basta conseguir una PVE para una sola perturbación entera del §5.
Esa PVE determina una pila real para $a$.
El resultado no abarca certificados cuyas secciones dejan de ser puras en cada eje.

## 2. Pilas y perfil de masas

Recorra las filas en orden de inserción.
Una PVE empieza con una masa $B$ y tiene $h\ge1$ filas.
La fila $j$ tiene espesor $b_j\ge1$.
La masa disponible y sus partes satisfacen
$$
 B+\sum_{j=1}^h b_j=n,\qquad
 M_j=B+\sum_{i<j} b_i=\sum_{l=1}^{k_j}u_{jl},\qquad k_j\ge2,\quad u_{jl}\ge1.
$$
Los cortes son las sumas parciales internas de la composición ordenada de $M_j$.
Cada corte $c$ genera la esquina $(c-1,M_j-c-1)$ en las dos coordenadas transversales.
La escalera es la unión de los divisores de todas esas esquinas.
El intervalo del eje restante es $[n-M_j-b_j,n-M_j)$.
Cada corte $c$ de la fila $j<h$ requiere algún corte siguiente en $[c,c+b_j]$.
Esto garantiza la inclusión de escaleras y el cierre por divisores.
Las esquinas del último nivel de cada intervalo tienen grado $n-3$.
El ideal es puro.

Recíprocamente, tome un certificado con secciones puras perpendiculares a un eje.
Agrupe las secciones no vacías consecutivas que coinciden.
Lea los grupos desde los exponentes mayores de ese eje.
Si el último exponente de un grupo es $t$, alguna esquina desaparece en $t+1$.
Aquí $t$ es el mayor exponente del grupo.
Esa esquina da un maximal global.
Como la sección es pura, todas sus esquinas tienen grado $n-3-t$.
Aquí usamos que el dual carece de colazos y $\deg H=n-3$.
Sus primeras coordenadas más uno son los cortes de una composición de $n-1-t$.
El cierre por divisores da las ventanas.
El número de secciones del grupo es su espesor.
Se recuperan exactamente los datos anteriores.

Una pila es real si empieza con un conjunto colineal de masa $B$.
En cada fila agrega un punto nuevo de peso $b_j$.
Agrupa los puntos anteriores según las rectas que determinan con el nuevo.
Las partes son las masas de esos grupos, en algún orden.
No se exige que el conjunto inicial contenga todos los puntos de su recta.

Sea $[v]$ el vector unitario en el índice de masa $v$.
Para una recta $L$, ponga $w_L=\sum_{p\in L}a_p$.
Sea $d_p$ el número de rectas por $p$.
La igualdad de series da el siguiente balance.
$$
 [B]+\sum_{j,l}[u_{jl}+b_j]
  -\sum_{j,l}[u_{jl}]-\sum_j(k_j-1)[b_j]
 =\sum_L[w_L]-\sum_p(d_p-1)[a_p].                                    \tag{2}
$$
Vale en todas las masas positivas hasta $n$, incluidas uno y dos.

En efecto, la serie $E_j$ de la escalera cumple
$$
 (1-t)^2 E_j=1-\sum_l t^{M_j-u_{jl}}+(k_j-1)t^{M_j}.
$$
Esto resulta de sumar los rectángulos entre cortes consecutivos.
Multiplique por $t^{n-M_j-b_j}(1-t^{b_j})$ y sume sobre $j$.
Los primeros términos telescopan a $1-t^{n-B}$.
Compare con el [numerador de rectas](DIFERENCIAS.md), §2.
Allí se enuncia la congruencia hasta grado $n-3$.
La misma inclusión y exclusión vale hasta grado $n-1$.
En efecto, solo se omitió el soporte vacío, cuya contribución tiene grado $n$.
En cada masa $v>0$ tome el coeficiente de $t^{n-v}$ en $1-(1-t)^3H$.
Se obtiene (2), también para $v=1,2$, pues las series coinciden completamente.

Toda pila real cumple (2).
Cada recta comienza con puntos del conjunto inicial o se forma durante las inserciones.
Una recta que empieza con menos de dos puntos aporta su primera suma al completarse la pareja.
Las incorporaciones posteriores reemplazan la masa previa por la nueva.
Cada punto inicial pierde una parte individual en cada recta distinta de la inicial.
Un punto nuevo $p$ de la fila $j$ es primero en $d_p-k_j$ rectas.
En ellas pierde después su parte individual.
El espesor aporta las restantes $k_j-1$ pérdidas.
El total individual es entonces $-(d_p-1)[a_p]$.
Equivalentemente, use la identidad por contracción en cada inserción.
El rango inicial es dos y la primera incorporación da rango tres.
El balance implica la igualdad de series hasta el grado $n-3$, que basta.

## 3. Descomposición de todas las masas

Llame representable a una masa que es suma de pesos, permitiendo repeticiones.
Primero no suponga (1).

**Cada masa $B,b_j,u_{jl}$ es representable.**
Proceda por inducción creciente sobre el valor de la masa.
Para $B$ use las partes de la primera fila.
Son estrictamente menores porque hay al menos dos.

Para una masa $v$ de tipo $u_{jl}$ o $b_j$ observe su signo negativo en (2).
El espesor aparece efectivamente porque $k_j-1\ge1$.
Al pasar los términos negativos al otro lado, se necesita una ocurrencia que lo compense.
Por tanto $v$ es algún peso $a_p$, es $B$ o es una suma $u_{ir}+b_i$.
En el último caso ambos sumandos son menores que $v$.
Si $v=B$, use directamente la descomposición recién indicada.
Esto prueba la afirmación sin suponer ningún orden entre las cancelaciones.

Suponga ahora (1).
Elija representaciones de $B$ y todos los $b_j$.
Al sumarlas se obtiene una representación de $n$.
Cada punto aparece exactamente una vez.
Así $B$ y los $b_j$ corresponden a una partición de los puntos en conjuntos
$$
 A,\ P_1,\ldots,P_h.
$$
Cada subconjunto de puntos tiene representación única, incluso si se admiten repeticiones.
En efecto, complete cualquier representación de su masa con los puntos del complemento.
Aplique entonces (1).

Ponga $S_j=A\cup\bigcup_{i<j}P_i$.
Cada representación de las partes $u_{jl}$ descompone $S_j$ en subconjuntos no vacíos $U_{jl}$.
Asimismo $u_{jl}+b_j$ corresponde a la unión disjunta $U_{jl}\cup P_j$.
La primera fila muestra $|A|\ge2$.
Ya podemos leer (2) como una identidad de vectores indexados por subconjuntos de puntos.

## 4. Detección de ternas

Fije tres puntos distintos.
En ambos lados de (2), sume los coeficientes cuyos subconjuntos contienen la terna.
A la derecha se obtiene uno si son colineales y cero en otro caso.
Esto usa que dos puntos determinan una única recta.

Toda terna de $A$ da uno a la izquierda.
En efecto, el término de $B$ aporta uno.
En cada fila posterior, la terna ya estaba presente.
Las contribuciones de $U_{jl}\cup P_j$ y $U_{jl}$ coinciden para esa terna.
Así $A$ es colineal, también cuando tiene solo dos puntos.

Para las demás ternas basta mirar la última fila en que aparece un punto suyo.
Las filas anteriores no contienen la terna completa.
Las filas posteriores dan cero neto por la misma cancelación.
En la fila decisiva $j$ hay tres posibilidades.

- Tres puntos nuevos aportan $k_j-(k_j-1)=1$.
- Dos nuevos y uno anterior aportan uno.
- Un nuevo y dos anteriores aportan uno si los anteriores comparten parte, y cero si no.

Suponga $|P_j|\ge2$.
Dos nuevos fijos son colineales con cada punto anterior.
Además, cualquier tercer nuevo está sobre esa misma recta.
Todos los puntos de $S_j\cup P_j$ serían colineales.
Pero dos puntos anteriores de partes distintas no son colineales con uno nuevo.
Existen porque $k_j\ge2$.
Esta contradicción obliga $|P_j|=1$.

Finalmente, dos puntos anteriores comparten parte exactamente cuando son colineales con el nuevo.
Las partes de cada fila son, por tanto, los grupos reales de contracción.
Se conserva el orden de las partes y se conservan todas las ventanas.
Esto prueba la rigidez.

## 5. Perturbación entera y descenso

Quite ahora (1).
Sea $q=2^s$ y elija
$$
 L=nq,\qquad a'_p=L a_p+q-2^p,\qquad n'=Ln+\sum_p(q-2^p).
$$
Cada perturbación $q-2^p$ es positiva.
Su suma $S$ vale $(s-1)q+1<L$, pues $n\ge s$.

Suponga $\sum_p c_pa'_p=n'$ con coeficientes enteros no negativos.
Como cada peso levantado supera $L$, la cantidad $t=\sum_p c_p$ es a lo sumo $n$.
La suma de perturbaciones con repeticiones es menor que $nq=L$.
Al reducir módulo $L$, esa suma debe ser exactamente $S$.
Por tanto
$$
 \sum_p c_p2^p=(t-s+1)q-1.                                            \tag{3}
$$
El lado izquierdo es positivo, de modo que $t\ge s$.

Reduzca la suma izquierda combinando dos potencias iguales inferiores a $2^{s-1}$.
Cada combinación disminuye en uno el número de sumandos.
Al terminar, todas las potencias inferiores a $2^{s-1}$ tienen multiplicidad cero o uno.
Por (3), sus multiplicidades son todas uno, reduciendo módulo $2^{s-1}$.
La potencia $2^{s-1}$ aparece entonces $2(t-s)+1$ veces.
La cantidad final de sumandos es $2t-s$.
No puede superar la cantidad inicial $t$.
Luego $t=s$ y no hubo combinaciones.
Se deduce que cada $c_p$ era uno.
Los pesos levantados satisfacen (1).

Una PVE que certifique la serie levantada es real por los §§3 y 4.
Conserve sus puntos y el orden de los grupos de cada fila.
Para cada subconjunto $I$, sus masas cumplen
$$
 \left\lfloor\frac{\sum_{p\in I}a'_p}{L}\right\rfloor=\sum_{p\in I}a_p .
$$
Cada ventana compara un corte, el corte siguiente y la suma del corte con un espesor.
Las tres cantidades son masas de subconjuntos, pues el punto nuevo no integra el corte anterior.
Aplique la parte entera tras dividir por $L$ a las dos desigualdades.
Obtiene exactamente una ventana de los pesos originales.
Así la misma pila real sirve para $a$.

Las implicaciones de pila real a PVE y de PVE a secciones puras eran inmediatas.
El argumento anterior prueba la implicación restante para cada simplificación fija.
Esto concluye la equivalencia. $\square$

## 6. Consecuencias y límites

El descenso conserva el conjunto inicial y los puntos de cada fila.
Por tanto la equivalencia universal también vale si se exige una recta inicial completa.
Esto identifica las versiones universales $A_L$ y $V_L$ de la [propuesta de noviembre](../../avances-2026-11-28/estrategia/PROPUESTA.md), §3.
Lo mismo ocurre si se prescribe el primer centro de borrado mediante su espesor.

Por ejemplo, [Dos ejes en el plano afín de nueve puntos](AG_DOS_EJES.md), §1, prescribe ese centro.
Para los pesos allí indicados, ninguna pila real termina insertando el punto $4$.
Levante esos pesos por el §5.
Ninguna PVE levantada puede tener último espesor $a'_4$.
En caso contrario, su descenso contradiría la obstrucción indicada.

La prueba identifica un límite de la estrategia de reasignación entre pisos.
No excluye las pilas reales con orden libre.
Tampoco excluye un certificado puro sin un eje de secciones puras.

## 7. Control finito

El [programa](control_secciones_puras.py) produjo este [registro](secciones_puras.log).
Use Python 3.10 o posterior con las aserciones activas.

~~~sh
python3 -B control_secciones_puras.py
~~~

Para comprobar (1), contamos representaciones no negativas mediante programación dinámica.
Cada contador se satura al llegar a dos.
Recorrimos 195 listas no decrecientes de tres a seis pesos entre uno y cuatro.
Todas sus perturbaciones dieron una representación única.

Para tres, cuatro y cinco puntos, usamos los prefijos de $(1,3,2,2,1)$.
Generamos las familias de rectas largas sin repetir pares.
Completamos las restantes con pares.
Los números de espacios etiquetados fueron uno, cinco y 31.

Tras el §3 bastan subconjuntos de puntos.
Recorrimos todos los conjuntos iniciales con al menos dos puntos.
Permitimos cualquier partición ordenada de los puntos restantes en bloques de inserción.
Para cada fila probamos todas las particiones no triviales del conjunto anterior.
Primero omitimos el orden de sus partes.
De 5213 listas, 1660 coincidieron con algún balance de rectas para los pesos levantados.
Cada lista aceptada fue real.
El mismo balance se mantuvo con los pesos originales.

Por último, recorrimos todos los órdenes de partes en las listas aceptadas.
De 84918 órdenes, 44900 cumplieron las ventanas levantadas.
Comprobamos las ventanas mediante dominación de esquinas.
En todos los casos se preservaron al descender.
Estos cálculos no intervienen en la prueba.
