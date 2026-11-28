# Las dos masas intermedias con tres puntos dobles

Sean tres clases de peso dos y todas las demás de peso uno.
Escribimos $V$ para la cantidad de unidades y $k+K=V+6$.
La segunda masa lineal es $J+2$. Conservamos la notación de
[la subdivisión de demandas](SUBDIVISION_DE_DEMANDAS.md).

## Segunda masa nueve

**Proposición.** Para $J=7$ el vector del dual es una O-sucesión pura.

Los espacios con cero o una recta pura ya tienen una
[prueba por incidencia](HISTOGRAMAS_DE_TRES_DOBLES.md).
Para los demás, la [tabla de parámetros](rondas_con_grados.log) dejó 2.202 quíntuplas.
Agrupamos sus alturas $H$ por $k,K,e$ y probamos ambas colinealidades $c$.
Para la posible cantidad $a$ de dobles en la principal usamos los rangos ya demostrados.
Sea $I$ la suma de longitudes de todas las rectas puras.
Entonces
$$H+2(e-1)\le I\le\min\left\{H+(e-1)\min(H,J+2),Ve,
\left\lfloor\tfrac{V+\sqrt{V^2+4Ve(e-1)}}2\right\rfloor\right\}.$$
La raíz procede del conteo de pares de rectas puras por unitario.
La [fórmula del primer momento](HISTOGRAMAS_DE_TRES_DOBLES.md) transforma este intervalo en límites para $R_1$.
Retenemos la envolvente de todas las alturas y cantidades $a$ compatibles.

Las otras proyecciones requieren sólo el área disponible
$A=kK+\binom k2-e+1-c$.
Sea $w_m=\binom m2-1$, y sea $p_m$ cualquiera de los seis pesos de proyección.
Reservamos una secundaria de masa $J+2$. El área restante suma $A-w_{J+2}$.
Como $w_m>0$ para todos los $m\ge3$, el cociente entre la proyección restante
y su área es un promedio ponderado de los $p_m/w_m$.
Cuando esa área vale cero, la contribución restante también vale cero.
Usar el mínimo y el máximo, redondeados hacia abajo, da cotas válidas para la suma entera.
Para $R_1$ intersectamos además el intervalo anterior.
Este [cálculo](cajas_sobre_primer_momento.py) da 1.686 cajas para $J=7$.

Aplicamos la subdivisión entera y su lema de reducción de etiquetas.
En una hoja individual también permitimos hasta dos adelantos.
Los [adelantos](cadenas_anticipadas.cpp) producen listas concretas de cadenas.
Se comprueban sus sumas, el orden estricto salvo empates máximos y la capacidad de cada fila.
Por tanto, su aceptación siempre construye el certificado requerido.
Una primera pasada cubrió 759 cajas. La segunda cubrió las 927 restantes.
[Primera pasada](cobertura_amplia7.log) · [Segunda pasada](cobertura_amplia7_segunda.log)
Una pasada única también verifica la unión y exporta los adelantos.
Así queda probada la proposición. $\square$

## Segunda masa diez

Para $J=8$ empleamos las [celdas determinadas por rectas testigo](SUBDIVISION_DE_DEMANDAS.md).
La primera cronología deja 890 quíntuplas y la segunda deja 397.
Se ensayan por separado todas las posibilidades de rectas testigo, cruces y colinealidad.

En cada tabla, las demandas son funciones afines de las multiplicidades.
Su término constante es el aporte de las rectas testigo secundarias.
Fijamos el primer prefijo regular $q$ mediante $R_q\ge k$ y, si corresponde, $R_{q+1}<k$.
La cronología previa da la cantidad necesaria de rondas regulares $U$ en caso de fallo.
Cuando esta deducción no aporta rondas, se conserva toda la tabla.
En otro caso se prueban todos los posibles segundos prefijos $1,\ldots,q$.
Para cada uno usamos los límites sobre $R_i$, sus diferencias, el área y las ofertas.
Si una historia sigue siendo posible, retenemos sus intervalos de demanda.
Tomamos su envolvente coordenada a coordenada.
Así todo fallo sigue incluido. Reemplazar la unión por esa envolvente sólo agranda el conjunto.
Agregamos las cotas al modelo de celdas y repetimos las seis proyecciones enteras.
El [generador](cajas_con_cronologia.py) recorre todas las tablas sin depender de muestreos.

La proyección dejó [390 cajas](cajas_cronologicas_8.dat).
La subdivisión visitó 3.444.622 nodos y certificó los 390 dominios completos.
[Registro](subdivision_8_completa.log)
La prueba cronológica independiente conserva exactamente las mismas 397 quíntuplas.
[Auditoría](../geometry/rev_cronologia_acoplada_8.log)

Para $J=7$, la pasada única visitó 73.973.660 nodos.
El segundo lector reconstruyó las asignaciones de los adelantos sin repetir la búsqueda original.
Verificó 56.405 cadenas y 201.532 asignaciones de filas en 4.660 casos.
Una tercera comprobación recalculó las 70.812 cotas y ensayó 250 espacios efectivos.
[Registro completo](subdivision_7_completa.log) · [Certificados comprimidos](resguardos_subdivision_7.dat.gz)
· [Asignación independiente](../local/rev_resguardos_cadenas_7.log) · [Primer momento](../local/rev_cajas_primer_momento.log)

**Teorema.** Toda matroide cuyo dual simplificado de rango tres tenga tres clases dobles
y las demás unitarias tiene una O-sucesión pura.
También se pueden multiplicar todos los pesos por el mismo entero positivo.

**Demostración.** El [barrido de masas cortas](HISTOGRAMAS_DE_TRES_DOBLES.md) cubre $J\le6$.
Las dos secciones anteriores cubren $J=7,8$.
La [subdivisión previa](SUBDIVISION_DE_DEMANDAS.md) cubre $J=9,10$.
La [cronología de masas grandes](CRONOLOGIA_DE_TRES_DOBLES.md) cubre $J\ge11$.
Estas posibilidades agotan los tamaños de la segunda recta.
La [dilatación común](../../continuacion-2026-11-27/informe.md) prueba la última afirmación. $\square$

Para repetir estos dos pasos desde las tablas archivadas, ejecutar `python3 reproducir_tres_dobles.py`.
La opción `--proyectar` regenera las 390 cajas. Requiere NumPy y SciPy.
El resto necesita Python 3 y un compilador C++17.

El [control independiente de las celdas](../geometry/rev_cajas_cronologicas_ocho.py) reconstruyó 124 espacios para $J=8$.
Verificó 5.952 formas y ubicó cada histograma en alguna de las 390 cajas. [Registro](../geometry/rev_cajas_cronologicas_ocho.log)

Hay una vía adicional para $J=8$ que omite la cronología dentro de cada celda.
Aplicando directamente las [seis proyecciones](proyectar_histogramas.py) a las 397 quíntuplas,
quedan [531 cajas más amplias](proyeccion_8_estatica.dat).
La misma subdivisión cerró todas tras 9.483.905 nodos.
Esto permite prescindir del refinamiento de cada tabla. [Registro](cobertura_r8_estatica.log)
