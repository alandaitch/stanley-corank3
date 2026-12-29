# Revisión de Cuatro impares mixtos y tres caras del núcleo

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Reducciones y escalera del cuarto centro

Revisé [Cuatro impares mixtos y tres caras del núcleo](CUATRO_IMPARES_MIXTOS.md). Para retirar las condiciones geométricas se invocan los resultados indicados allí. Bajo las condiciones geométricas, en los casos $U=3,4$ una recta que contuviera el núcleo de los dobles dejaría a lo sumo cuatro puntos fuera. Por eso el núcleo tiene rango tres. El presupuesto (1) se deduce de la primera diferencia en grado $r-2$, en el que no intervienen los numeradores de puntos de pesos a lo sumo tres. Para $U=3$ los dobles se reparten entre al menos dos direcciones desde cada triple. Al reducirlo cada una ahorra una unidad o más, suficiente para usar [Conos en tres caras](CONOS_EN_TRES_CARAS.md), en adelante CC.

En el §2 se conservan las cotas individuales de las caras y la lista de tamaños largos. El principio de separación de CC necesita para dos largas distintas que sus tamaños sumen a lo sumo $n+1$, lo cual se conserva. Como se explica en el §6 de [Cuatro unitarios sin terna](CUATRO_UNITARIOS_INSERTOS.md), no hace falta que las tres compartidas sigan disjuntas en los datos numéricos. Verifiqué los dos primeros criterios de coste en esa referencia. En el tercero los traslados de CC se hacen en caras activas, así que no cambian los extremos de la tercera.

La sección con tercer exponente cero se divide por los umbrales $w_1,w_2$. En la región superior a ambos umbrales se ve la escalera dilatada de la tercera cara, desplazada. En la franja con primer exponente bajo el umbral y segundo por encima se admiten $2(n-b)$ posiciones del segundo exponente desde $w_2$. La otra franja recibe $2(n-d)$ posiciones del primero desde $w_1$. Así se recuperan los extremos $2b+w_1,2d+w_2$, incluso si el tamaño básico es cero. La sustitución de $c$ en tipo 0, o el alargamiento del primer bloque en tipo 1, produce un único incremento de $w_3$ en la suma de las partes. La subdivisión no elimina ninguno de los cortes anteriores después de ese ajuste. Cada esquina anterior queda dominada y el pegado con $w_4$ capas recibe toda la proyección. La pureza se sigue porque las dos partes tienen los maximales en el mismo grado final.

Comprobé también la serie. Para un conjunto de centros usados por el complemento, cada centro ausente aporta $y^{w_i}$ y el uso de uno aporta $1-y^{w_i}$ en el numerador. Con un centro usado se divide su factor por $1-y$ y se evalúa el resto en rango dos. Cada grupo de dobles aporta una corrección que depende únicamente de su tamaño. Con dos se necesitan dobles fuera de la recta común. Queda el intervalo de longitud $2(n-k)$ y aparecen dos factores $[w_i]_y$. Con tres centros solo la terna colineal, si existe, sigue exigiendo un doble fuera de su recta. Con cuatro el complemento ya genera. En las capas del cuarto centro la misma separación se lee en la escalera de su contracción, distinguiendo si se han alcanzado dos bloques. Por ello las contribuciones agregadas son invariantes bajo los cambios de tamaños entre rectas con los mismos pesos incidentes.

## 2. Un triple

Rehice las tres cuentas de capacidades y costes del §3. En tipo 0 el presupuesto implica $Z+2X\le n+8$. Por tanto $n-Z/2-X\ge-1/2$ para $n\ge7$, suficiente por integridad. En la primera lectura observé que el límite real podía ser negativo en $n=7$. La versión actual lo explicita.

Cuando una parte $k$ no se puede colocar, se han ocupado al menos $f_i+f_3-2(k-1)$ posiciones. Al contar la parte rechazada y usar $k-3\le\delta$ resulta $f_i+f_3\le C+1$. Las dos distribuciones con terna excluyen el fallo. En tipo 0, $c+f-2g\ge-4$, con igualdad solo en $c=d=f=1$. Las otras igualdades fuerzan $n=7$, $e=L=P=0$ y todas las partes anteriores de tamaño tres. Para $k>3$ no hay parte anterior y el máximo por exteriores es cuatro, lo que da $a=b=2$. Poner el cero en la fila $i$ permite alojar el cuatro. Para $k=3$ las capacidades posibles son dos o cinco. Se puede tomar un tres por cada capacidad cinco. El tres de la cuarta se obtiene de un tres en la tercera o de la diferencia $b-e$.

Para el relleno, los unos de la tercera se copian en la cuarta y cada parte larga impar de la tercera necesita un uno más en la cuarta. Esto da $\Omega$ y su paridad. Las sustituciones de doses en la tercera mantienen el refinamiento cuando la cuarta ya se dividió completamente. En tipo 1 con triple exterior la cota de $T$ queda a lo sumo una unidad por debajo de la requerida, suficiente por paridad. Con el triple en la terna el único déficit posible exige $d=f=1$ y $H=0$ con capacidades sin cambio. En ese caso cada capacidad impar necesitaba un uno también en la distribución inicial.

En el tipo 0 comprobé (*) y su separación en $H=6,3,0$. El término $H-\lfloor H/3\rfloor+2\delta$ supera cuatro para una parte de tamaño al menos cuatro o tres partes de tamaño tres. Cuando $H=6$ se recibe un tres en cada una de las dos filas. Para $H=3$ se puede hacer par el hueco de la tercera, dejando $\Omega\le2+\Delta$. Un posible déficit exigiría que los tamaños compartidos fuesen los de las tres capacidades cinco. Ya debían existir dos unos en los datos originales. Para $H=0$, al juntar las paridades minoritarias en la misma fila las otras dos capacidades tienen igual paridad. Si ambas son impares y hay menos de dos unos, cada trío debe tener una minoría y la fila restante es impar, luego $T=1$. Cambiar el trío en el que se puede dejar la minoría para la tercera fila da dos capacidades pares y una sola diferencia impar. Si en ninguno se puede, las cotas $Z,E\ge2$ y $T=1$ fuerzan los tríos $(1,1,0),(2,1,1)$.

En el caso especial comprobé directamente el ideal completo. En el orden de ejes $(1,3)$ de la segunda cara usé los tamaños $(2,2,2,1)$, con el uno hacia el vértice 1. Las proyecciones y el inserto son los del texto. Resultan 914 monomios y 33 maximales en grado 17, con vector
$$
 (1,3,6,10,15,21,28,36,45,55,66,78,91,105,117,117,87,33).
$$
Para obtener independientemente la serie geométrica partí de todas las parejas de pesos y quité las contenidas en cada recta larga de la simplificación. El numerador de cada recta descuenta los soportes de rango dos incluidos en ella. Tras descontar también los de rango cero y uno y dividir por $(1-y)^3$, se obtiene el mismo vector.

Al revisar el coste, cada grupo de dobles de tamaño al menos dos por el triple ahorra dos. Ningún grupo supera $n-3$, así que con al menos tres grupos se ahorran cinco. Cuando solo hay dos se ahorran cuatro. En el caso con terna por el triple, si $b=0$ hay un ahorro adicional en una recta no contada entre los grupos anteriores. Si $b>0$ se conserva la unidad de ahorro al suprimir el cuarto centro. En los casos restantes se aplica una de las otras dos condiciones de coste, usando una compartida grande o dejando la tercera cara inactiva como en el texto.

## 3. Dos triples

La deducción de $2+2n$ en (1) deja dos unidades. Con los dos triples en la misma recta el coste residual es el número de unitarios en ella. Con solo uno es $k+j-1$ para $k$ dobles y $j$ unitarios. De ahí que las únicas privadas posibles sean de tamaños uno y dos para los unitarios, y de uno a tres para los triples.

Comprobé las capacidades de las tres distribuciones. En tipo 0 el traslado de los doses a la tercera fila cabe incluso con $P=2$, porque entonces $c\le1$ y los otros compartidos de esa fila son cero. En la terna con dos triples, $n-z\ge5$ y $d+f\le1$ aseguran lugar para el posible dos de triple. En la terna con un triple $b+d+f+P\le1$ asegura sitio para el posible dos de unitario. Los unos de la cuarta permiten siempre la subdivisión. Como puede haber a lo sumo una privada de triple de tamaño tres, el ahorro al reducir ambos pesos es al menos $2(n-z)-1\ge7$, suficiente para $B\le2n-3$.

## 4. Control y segunda lectura

Escribí el [programa independiente](revision_cuatro_impares_mixtos/prueba.py) antes de consultar el programa del artículo. El [registro](revision_cuatro_impares_mixtos/prueba.log) se reproduce desde su carpeta con

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~

En los casos con un triple se enumeran también las particiones de las privadas del triple y se exige que las demás privadas admitan alguna asignación inicial a los unitarios. Se prueban posibles destinos de las largas y se calculan los lugares disponibles para doses en la cuarta fila. Cuando es necesario se varía la asignación de las compartidas. Los perfiles con dos triples se generan con el presupuesto residual y con las cuatro listas privadas originales. En ambos casos se calcula el coste posterior de las tres caras admitiendo el máximo coste par disponible para libres. El recorrido incluye perfiles que podrían no provenir de matroides.

| Triples | Dobles | Sin terna | Terna con cero o dos triples | Terna con un triple |
|---:|---:|---:|---:|---:|
| 1 | 7 a 11 | 109 705 | 33 924 | 66 075 |
| 2 | 7 a 30 | 35 340 | 4 872 | 2 976 |

En la primera fila se usan las tres orientaciones del §3 y en la segunda las del §4. La enumeración del artículo agrupa los tamaños de las privadas del triple y utiliza otro intervalo de $n$, de modo que difieren los recuentos. Los dos recorridos identifican el caso de la escalera especial y obtienen sus mismos coeficientes. Releí la demostración con la cota corregida en $n=7$ y ejecuté el programa del artículo. Su salida coincidió con el registro. No quedan objeciones pendientes a la demostración a mano.
