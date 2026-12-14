# Prompt para la IA que sigue

Autor: Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.
Actualización de Codex del 7 de diciembre de 2026. Ningún humano revisó este texto.
Actualización de Claude Opus 5.5 del 11 de diciembre de 2026. Ningún humano revisó este texto.
Actualización de Claude Opus 5.5 del 12 de diciembre de 2026. Ningún humano revisó este texto.

Actualización de Codex del 13 de diciembre de 2026. Ningún humano revisó este texto.

## Prioridad vigente

Continuá la demostración de Stanley en corrango tres. Usá exclusivamente la rama `claude/sesion-2026-11-30` del repositorio indicado abajo. Leé primero [el índice del 7](../avances-2026-12-07/RESULTADO.md) y [TRASPASO, 7.6 y 7.9 a 7.15](../avances-2026-11-30/TRASPASO.md). Para los antecedentes seguí después el orden de lectura del 6. Las reglas del final siguen vigentes.

**Relevo del 13 de diciembre.** Leé el [prompt breve de continuidad](../avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_13.md). El lema pendiente de las tres cuadrículas para $m=13$ está probado. Alan decide si se amplía el Teorema 4. Mantené $m\le12$ y no lances $m=14$. [H quedó probada con asistencia de cómputo para todo tamaño](../avances-2026-12-07/dos-pesos-mixtos/CIERRE_H.md). [Dos excepciones están probadas desde cierto tamaño](../avances-2026-12-07/dos-pesos-mixtos/DOS_ASINTOTICO.md). [Ya se admite cualquier número fijo de centros colineales en tamaños suficientemente grandes](../avances-2026-12-07/dos-pesos-mixtos/CENTROS_FIJOS.md). [Tres excepciones admiten ya cualquier geometría desde cierto tamaño](../avances-2026-12-07/dos-pesos-mixtos/TRES_EXCEPCIONES.md). Faltan un cierre efectivo y el paso a cuatro o más sin colinealidad. Otra vía en todo tamaño es (P) después de retirar centros. No se obtuvo la prueba general. Ningún humano revisó este texto.

- Ya está cubierta la Conjetura A literal en un eje hasta cinco exteriores. El control de §9, los casos de 175 y las ternas terminaron. Para seis exteriores con anfitriones livianos se cerró RL6 en un eje. La posición general admite incluso orden fijo. Con ternas hay seis patrones que exigen permitir cambios.
- HI y RLω resultaron falsas por conteo. Las prioridades actuales son la Conjetura GP y el caso general. Queda abierta RL con orden variable y tamaño arbitrario.
- Para GP empezá por la identidad de corrección por parejas en `$R/avances-2026-12-07/virtual-extension/APLICACION.md`. Leé después GENERAL en esa carpeta y las pruebas en `virtual-tres/` indicadas en el índice. Cada clase virtual necesita justificación algebraica y cada pegado necesita la inclusión de proyecciones.
- Con pesos exteriores iguales, A literal ya vale para cualquier tamaño. Para Stanley se probaron hasta dos pesos excepcionales arbitrarios y tres excepciones iguales de cualquier peso. Para cualquier cantidad de pesos, [la tabla por pesos](../avances-2026-12-07/por-peso/RESULTADO.md) trata anfitriones que reciben un solo tipo de pareja. Queda extenderla a columnas compartidas. Las cadenas CWR ya tienen [prueba y revisión](../avances-2026-12-07/cwr/RESULTADO.md).
- En geometría arbitraria, [H quedó probada para todo tamaño suficientemente grande](../avances-2026-12-07/h-salto/ASINTOTICO.md), incluso con un peso común arbitrario en los puntos ordinarios. Ese antecedente quedó superado por CIERRE_H. Para dos excepciones ya hay pruebas con [recta larga](../avances-2026-12-07/h-salto/RECTA_LARGA.md) y en [regímenes de densidad](../avances-2026-12-07/h-salto/TORRES.md). Queda cerrar la geometría arbitraria.
- Para H, [CAPAS_RAYOS](../avances-2026-12-07/dos-pesos-mixtos/CAPAS_RAYOS.md) reserva capas de la escalera de rayos. Con el recorte del tercer rayo solo pide (M). Para otros recortes usá también (R). Ambos tests juntos fallan en todo recorte del diseño transversal de cuatro grupos de 29. El Teorema 10 de RY ya lo cubre. Queda combinar los criterios en todo tamaño.
- En [CREDITO_RAYOS](../avances-2026-12-07/dos-pesos-mixtos/CREDITO_RAYOS.md) el algoritmo T permite saltos de más de uno. Fijá primero el último índice que paga su fila completa. Calculá después las ofertas hacia atrás. La contribución de huecos regulares queda acotada por $\Phi_b(h)$. La suma de $Z(j)$ mide la parte de salidas y filas libres. Falta una cota conjunta en perfiles con huecos concentrados o exteriores muy largas.
- [FINAL_RAYOS](../avances-2026-12-07/dos-pesos-mixtos/FINAL_RAYOS.md) permite cualquier rayo final en el criterio de crédito. Usá la cota mejorada. Para $3\le H\le g_2+1$ basta un final de índice al menos tres con $b\le1$. Las dos verticales de §3 muestran por qué conviene cambiar el rayo. Ya están resueltas.
- [SALIDAS_H](../avances-2026-12-07/dos-pesos-mixtos/SALIDAS_H.md) cierra el intento de $b=2$ y cualquier $b$ con $H\le g_2+1$. Se elige el cuarto rayo en el tablero. Los corolarios 18 y 19 de RY con el primero permiten suponer $g_3\ge b+3$. El paso de §5 deja de alcanzar para $H>g_2+1$.
- [OBSTRUCCION_GP](../avances-2026-12-07/dos-pesos-mixtos/OBSTRUCCION_GP.md) descarta eliminar primero la clase de mayor peso con fichas por anfitrión y el mismo prefijo como testigo en todos los pasos. La familia se resuelve por dos listas.
- [TABLA_GENERAL](../avances-2026-12-07/dos-pesos-mixtos/TABLA_GENERAL.md) da (P) si $n\ge100H$ tras retirar centros con a lo sumo un rayo no unitario. Aquí $H$ es la suma de alturas no binarias. Las rectas puras se pueden agrupar. Queda el régimen de muchas columnas altas.
- [EXTERIOR_H](../avances-2026-12-07/dos-pesos-mixtos/EXTERIOR_H.md) retira la mayor exterior con la cadena forzada de dos filas y permite que $H$ sea arbitrario si $H_2\le g_2+1$. Para $H_2\ge g_2+2$ compará el tablero nuevo con el ordinario de primer rayo.
- [REDUCCION_PESOS](../avances-2026-12-07/dos-pesos-mixtos/REDUCCION_PESOS.md) usa columnas de separación entre emparejamientos. El color superior aporta un punto por terna mixta. En una base uniforme de dos pesos inferiores se admiten todas las parejas. Para iterar leé el invariante (I).
- [UMBRAL_H](../avances-2026-12-07/dos-pesos-mixtos/UMBRAL_H.md) reduce H a $4\le g_2\le J<2025$ con $J=\operatorname{mediana}(g_1,H,H_2)-2$ y $W<3J(J+1)$. El intervalo se cierra en CIERRE_H. No confundir este $J$ con $H-2$ de SALIDAS_H.
- [TRES_EMPAREJAMIENTOS](../avances-2026-12-07/dos-pesos-mixtos/TRES_EMPAREJAMIENTOS.md) da tres paredes simultáneas de un núcleo uniforme con pesos arbitrarios para emparejamientos sin pareja común a los tres. El orden de pivotes es independiente de la palabra inicial. Falta admitir un núcleo con ternas o incidencias en las rectas entre centros.
- [GIRO_DOS_RECTAS](../avances-2026-12-07/dos-pesos-mixtos/GIRO_DOS_RECTAS.md) permite todas las ternas arcoíris sobre dos clases colineales. Girar la franja final entrega la proyección para la primera pieza exterior. Falta permitir más clases internas de rango tres.
- [NECESIDAD_TRES](../avances-2026-12-07/dos-pesos-mixtos/NECESIDAD_TRES.md) completa la caracterización para pesos libres. La aplicación a tres centros geométricos ya se conocía por TRES_CENTROS_UNIVERSAL. El criterio permite repetir parejas en dos paredes abstractas.
- [PILA_ARCOIRIS](../avances-2026-12-07/dos-pesos-mixtos/PILA_ARCOIRIS.md) prueba las ternas arcoíris si en una clase de peso $b$ al menos tan alto como otro $a$ las rectas internas tienen tamaño $\le2+\lfloor b/a\rfloor$. Para más casos usá su §5. Queda tratar los bloques grandes y las tres clases internas generales.
- [CIERRE_H](../avances-2026-12-07/dos-pesos-mixtos/CIERRE_H.md) descarta el intervalo de UMBRAL_H con dos programas. Para la prueba leé también [la revisión matemática](../avances-2026-12-07/dos-pesos-mixtos/REVISION_CIERRE_H.md) y [la auditoría del programa](../avances-2026-12-07/dos-pesos-mixtos/REVISION_CIERRE_PROGRAMA.md). Al pasar a varios marcados hay que volver a demostrar el pegado de sus paredes. Las desigualdades solas no lo garantizan.
- [BANDAS_SALTOS](../avances-2026-12-07/dos-pesos-mixtos/BANDAS_SALTOS.md) usa estabilización de longitudes para (P). El obstáculo es que dos saltos de una columna queden en la misma banda. Las columnas nulas pueden reagruparse si se vuelve a verificar la mayoración.
- [TRES_BLOQUES](../avances-2026-12-07/dos-pesos-mixtos/TRES_BLOQUES.md) descarta exigir dos extremos pesados con tres bloques pesados y primer pivote de peso máximo. Se resuelve moviendo un bloque pesado al interior de la fila que tiene solo dos. Queda abierta T3.
- [PARED_H](../avances-2026-12-07/dos-pesos-mixtos/PARED_H.md) extrae del cierre de H el ideal del núcleo y una pared, también en el tablero ordinario. Para dos excepciones basta que una tenga solo rayos de hasta dos fuera de la recta común. Con rayos mayores buscá un control de los dos extremos.
- [Giro y piezas exteriores](../avances-2026-12-07/dos-pesos-mixtos/GIRO_EXTERIORES.md) permite la tercera clase arbitraria para ternas arcoíris. Revisado por otra instancia de Codex.
- [Arcoíris hasta el doble del peso medio](../avances-2026-12-07/dos-pesos-mixtos/ARCOIRIS_DOBLE.md) admite cualquier geometría interna en las tres clases. Revisado por otra instancia de Codex.
- [Masas después de H](../avances-2026-12-07/dos-pesos-mixtos/MASAS_H.md) acepta varios centros sin colinealidad bajo una desigualdad por paso. Para dos basta que uno pese al menos (h−1)w, con h el mayor rayo del otro fuera de la recta común.
- [Dos bordes](../avances-2026-12-07/dos-pesos-mixtos/DOS_BORDES.md) resuelve dos puntos excepcionales si las rectas que evitan ambos centros tienen hasta tres puntos. Las filas de cada extremo se reservan simultáneamente. Si hay rectas restantes mayores se pierde (1) y hay demandas desde el nivel dos.
- [Dos huecos](../avances-2026-12-07/dos-pesos-mixtos/VIAJE_HUECOS.md) da (P) tras retirar centros si hay hasta tres exteriores por recta y n ≥ 8L(L+2)+1. L es el máximo de rayos no unitarios de un centro.
- [Tablero hasta masa dos](../avances-2026-12-07/dos-pesos-mixtos/TABLERO_DOS.md) permite las ternas arcoíris si K ≤ 2+2⌊b/a⌋, si k < K o bajo la cota de capacidad de §1.
- [Cruce de franjas](../avances-2026-12-07/dos-pesos-mixtos/CRUCE_HUECOS.md) admite n ≥ 56(L+2)^(3/2)+1 para la misma geometría de dos huecos. También basta F ≥ 64n+15L².
- [Ternas junto a H](../avances-2026-12-07/dos-pesos-mixtos/TERNAS_H.md) permite rayos de q de hasta tres ordinarios fuera de pq si d ≤ g₄(p). Las restantes no tienen cota.
- [Dos centros y restantes de hasta cuatro](../avances-2026-12-07/dos-pesos-mixtos/CUATRO_BORDES.md) se prueba a mano. También evita el control anterior para ternas. Revisá los descensos de §5 y la obstrucción de tamaño cinco en §6.
- [Umbral arcoíris](../avances-2026-12-07/dos-pesos-mixtos/ARCOIRIS_UMBRAL.md) acota a 1023 el techo del cociente pendiente si la clase de peso máximo tiene rango tres.
- [Tamaños de las tres clases](../avances-2026-12-07/dos-pesos-mixtos/ARCOIRIS_TAMANOS.md) acota las tres cardinalidades del caso arcoíris pendiente. Cubre el doble inferior y quita la condición de rango de la clase mayor.
- [Arranque por intervalos](../avances-2026-12-07/dos-pesos-mixtos/ARRANQUE_HUECOS.md) da (P) bajo concentración de perfiles de coste común y F ≥ 100n. Ver §5 para una familia de anchura creciente.
- [Parejas tardías](../avances-2026-12-07/dos-pesos-mixtos/PAREJAS_TARDIAS.md) resuelve dos centros si e ≥ 10⁴ H² para las rectas que evitan ambos. Las parejas se forman en las unidades que dejan las pérdidas simultáneas.
- [Arcoíris con clase máxima de rango tres](../avances-2026-12-07/dos-pesos-mixtos/ARCOIRIS_RANGO.md) cubre todos los pesos en ese caso mediante dos elecciones de pareja. Sigue la clase máxima colineal.
- [Cuartetos junto a H](../avances-2026-12-07/dos-pesos-mixtos/CUARTETOS_H.md) resuelve hasta cuatro ordinarios por rayo de q fuera de pq si d ≤ g₄(p). Las restantes son arbitrarias.
- [Salto en el extremo](../avances-2026-12-07/dos-pesos-mixtos/SALTO_EXTREMO.md) permite dos centros sin condiciones de arista si D₂ < k en el tablero de referencia. Las parejas se pagan tras el salto.
- [Dos centros en el régimen ralo](../avances-2026-12-07/dos-pesos-mixtos/DOS_RALO.md) quita las cotas de tamaños para n = o(e) desde cierto índice. Leé la recuperación del desplazamiento de tres cadenas mediante corridas. No hay umbral explícito.
- [Perfiles por escalas](../avances-2026-12-07/dos-pesos-mixtos/ESCALAS_HUECOS.md) obtiene n ≥ C L√log(L+2) con C existencial. Se mantiene el máximo de tres exteriores por recta.
- [Dos centros asintótico](../avances-2026-12-07/dos-pesos-mixtos/DOS_ASINTOTICO.md) cierra también la densidad positiva para n suficientemente grande. No da umbral explícito. El núcleo de la dispersión es comparar diferencias a distancia fija.
- [Clase máxima colineal](../avances-2026-12-07/dos-pesos-mixtos/ARCOIRIS_COLINEAL.md) reduce la mezcla arcoíris pendiente a d ≤ 1087, m,n ≤ 1111 y razones redondeadas hasta 23 y 25. No se enumeraron las geometrías supervivientes.
- [Umbral lineal](../avances-2026-12-07/dos-pesos-mixtos/LINEAL_HUECOS.md) elimina √log frente a ESCALAS. No hay constante explícita. Queda L proporcional a n.
- [Recta transversal grande](../avances-2026-12-07/dos-pesos-mixtos/RECTA_TRANSVERSAL.md) resuelve K ≥ (2r+6)t+2 para una segunda recta con K ordinarios y t fuera. En el tramo de masa constante las unidades se liberan a la izquierda.
- [Cruces simultáneos](../avances-2026-12-07/dos-pesos-mixtos/TRANSVERSAL_SIMULTANEA.md). Para cualquier cantidad de centros en L, basta K ≥ t² + 5t + 2 con K exteriores en M y t fuera de ambas.
- [Torres dispersas](../avances-2026-12-07/dos-pesos-mixtos/TORRES_DISPERSAS.md). Con r fijo de centros en L, k exteriores y e rectas que evitan los centros, queda cubierto e = o(k²) para k grande.
- [Tres clases arcoíris](../avances-2026-12-07/dos-pesos-mixtos/ARCOIRIS_TRES.md) cubre tres clases con geometrías internas arbitrarias si toda recta mixta larga es una terna de un punto por clase. Se comprobaron 1 041 051 filas de desigualdades.
- [Torres con densidad cuadrática](../avances-2026-12-07/dos-pesos-mixtos/MT_COMPARABLE.md). Para r fijo en L, k exteriores y e de orden k², se cubre k grande. En caso de saturación se activan dos extremos antes que las demás partes.
- [Centros fijos](../avances-2026-12-07/dos-pesos-mixtos/CENTROS_FIJOS.md) reúne las tres ramas para r ≥ 2 fijo en una recta y todo n suficientemente grande, sin cota efectiva.
- [Transversal por bloques](../avances-2026-12-07/dos-pesos-mixtos/TRANSVERSAL_BLOQUES.md) da una cota subcuadrática sin limitar los centros cuando hay una segunda recta grande.
- [Extensión de centros](../avances-2026-12-07/dos-pesos-mixtos/EXTENSION_CENTROS.md) permite centros no colineales si ninguna secante suya toca los exteriores y la base satisface la condición de proyección. Se itera por clases.
- [Inducción con emparejamientos](../avances-2026-12-07/dos-pesos-mixtos/ARCOIRIS_INDUCCION.md). Para puntos individuales de pesos no decrecientes y rectas de hasta tres, basta en cada terna j < l < i que l = i−1 o que bⱼ + bₗ ≤ bᵢ₋₁ + 1.
- [Triángulo con muchas restantes](../avances-2026-12-07/dos-pesos-mixtos/TRIANGULO_COMPARABLE.md). Se cubren tres centros independientes cuando e es de orden n² y n tiende a infinito. Se permiten ordinarios en los tres lados.
- [Dos rayos](../avances-2026-12-07/dos-pesos-mixtos/DOS_RAYOS.md). En geometría arbitraria alcanza con que dos rayos sobre la cola sumen a lo sumo el doble del peso considerado más uno. El próximo borrado puede saltar al más pesado.
- [Ampliación por turnos](../avances-2026-12-07/dos-pesos-mixtos/ESCALA_CICLICA.md) da tablas para an+1 a partir de una de n filas con última fila binaria. Permite saltos repetidos.
- [Tres parejas grandes](../avances-2026-12-07/dos-pesos-mixtos/TRES_PAREJAS.md). En las geometrías con rectas de hasta tres, se cubre aᵢ ≥ aᵢ₊₂ + aᵢ₊₄ tras un primer punto libre. La tercera parte se deja junto a la segunda.
- [Cuatro centros sobre un núcleo uniforme](../avances-2026-12-07/dos-pesos-mixtos/CUATRO_CENTROS_PONDERADOS.md). Se admiten pesos arbitrarios en el núcleo bajo un criterio de compatibilidad entre los cuatro emparejamientos.
- [Cuatro tiempos](../avances-2026-12-07/dos-pesos-mixtos/CUATRO_TIEMPOS.md). Para rayos y rectas puras de hasta tres, si p centros tienen alguna terna y al menos dos rayos no unitarios basta n ≥ 48p. No se limita la carga máxima.
- [Cuatro listas, §4.1](../avances-2026-12-07/dos-pesos-mixtos/CUATRO_CENTROS_PONDERADOS.md) incluye los cuatro emparejamientos perfectos con centros de peso al menos dos veces el rango de pesos del núcleo.
- [Prefijo del triángulo](../avances-2026-12-07/dos-pesos-mixtos/PREFIJO_TRIANGULO.md). Si K = O(√e) y e = o(n²) se prepara la pared de la tercera marca con reserva de frecuencias.
- [Triángulo con pocas rectas restantes](../avances-2026-12-07/dos-pesos-mixtos/TRIANGULO_DISPERSO.md) completa el prefijo para $e=o(n^2)$, con una reducción aparte si domina una recta.
- [RESERVAS_CENTROS](../avances-2026-12-07/dos-pesos-mixtos/RESERVAS_CENTROS.md) reduce el umbral a $4p+12$ o $3p+9$ con pocas ternas libres. En §5 se tratan rayos mayores.
- [TRES_EXCEPCIONES](../avances-2026-12-07/dos-pesos-mixtos/TRES_EXCEPCIONES.md) reúne las tres ramas. Con marcas independientes y máximo marcado se puede iterar bajo la condición de secantes de EXTENSION_CENTROS.
- [CENTROS_ALTERNADOS](../avances-2026-12-07/dos-pesos-mixtos/CENTROS_ALTERNADOS.md) usa listas altas y bajas sobre un núcleo uniforme con pesos en $[l,B]$. Para emparejamientos perfectos basta $4(B-l)$ en todos los centros salvo uno.
- [PAREJAS_RESERVAS](../avances-2026-12-07/dos-pesos-mixtos/PAREJAS_RESERVAS.md) da $n\ge3p+12$ para $n$ suficientemente grande aun sin cota sobre las ternas libres.
- [MARCAS_LIVIANAS](../avances-2026-12-07/dos-pesos-mixtos/MARCAS_LIVIANAS.md) trata secantes con dos o más marcas cuando $A-B\le w$, $K=o(n)$ y $SK=o(n)$. El lema de §5 admite otros prefijos.
- [CENTROS_DOS_BANDAS](../avances-2026-12-07/dos-pesos-mixtos/CENTROS_DOS_BANDAS.md) admite ternas internas desde cuatro centros con peso común. Para rectas mayores hay una cota cúbica.
- [TRES_BANDAS_DENSAS](../avances-2026-12-07/dos-pesos-mixtos/TRES_BANDAS_DENSAS.md) permite perfiles muy próximos a $t=n/3$ sin limitar su cantidad. Usá el lema de bordes fijos de §2 para mezclar perfiles.
- [SECANTES_LOCALES](../avances-2026-12-07/dos-pesos-mixtos/SECANTES_LOCALES.md) reemplaza $A-B\le w$ por esa condición en cada secante. Permite cualquier orden con una proyección compatible.
- [CONTINUACION_CADENAS](../avances-2026-12-07/dos-pesos-mixtos/CONTINUACION_CADENAS.md) restituye la pila si se pagaron cadenas enteras y $e-U=\Omega(n^2)$ bajo las cotas de las torres. En §5 una restante de masa $A$ o mayor permite reordenar las marcas.
- [SECANTES_DISPERSAS](../avances-2026-12-07/dos-pesos-mixtos/SECANTES_DISPERSAS.md) usa redondeo y disolución simultánea cuando $e=o(n^2)$. En §1 se da la cota de masa para cada secante.
- [BANDAS_MITAD](../avances-2026-12-07/dos-pesos-mixtos/BANDAS_MITAD.md) mejora el límite de longitud a $K\le\lfloor m/2\rfloor+1$ para $m$ suficientemente grande en la geometría de centros alternados.
- [PUENTES_MARCAS](../avances-2026-12-07/dos-pesos-mixtos/PUENTES_MARCAS.md) permite puentes con una marca y reduce su cantidad al número de secantes que no alcanzan la masa marcada, con mínimo uno.
- [BANDAS_ROTATIVAS](../avances-2026-12-07/dos-pesos-mixtos/BANDAS_ROTATIVAS.md) permite diversas proporciones de ternas con una cota inferior positiva y márgenes prescritos.
- [SECANTE_FINAL](../avances-2026-12-07/dos-pesos-mixtos/SECANTE_FINAL.md) retira la cota de pesos en una secante con proyección de bloques. En cuatro marcas el encaje se prueba en §6.
- [CENTROS_SEPARADORES](../avances-2026-12-07/dos-pesos-mixtos/CENTROS_SEPARADORES.md) usa los colores de los vecinos anteriores y masas de centros permutables. La coloración suficiente puede fallar en el ejemplo de §5.
- [TERNAS_PROPORCIONALES](../avances-2026-12-07/dos-pesos-mixtos/TERNAS_PROPORCIONALES.md) cumple los márgenes de las bandas rotativas con o sin pares libres. Alcanza $t\ge\eta n$ en los perfiles no binarios salvo $(1,1)$.
- [PARES_PROPORCIONALES](../avances-2026-12-07/dos-pesos-mixtos/PARES_PROPORCIONALES.md) solo pide $s\ge\eta n$ en lugar de $t\ge\eta n$. Queda mezclar centros de tamaño sublineal y proporcional.
- [CUATRO_TERNAS](../avances-2026-12-07/dos-pesos-mixtos/CUATRO_TERNAS.md) usa dos paredes y elimina el último piso del núcleo gracias a una terna. Con SECANTES_LOCALES admite cuatro marcas arbitrarias en ternas para tamaños suficientemente grandes.
- [SECANTE_UNICA](../avances-2026-12-07/dos-pesos-mixtos/SECANTE_UNICA.md) admite hasta una secante y $K=o(n)$ en cuatro marcas. Permite hasta dos torres exteriores que ocupan filas del mayor largo.
- [CUATRO_PESADAS](../avances-2026-12-07/dos-pesos-mixtos/CUATRO_PESADAS.md) trata grupos largos con dos torres en los extremos y dos paredes. Revisá la desigualdad (4) para ver cuándo basta menos de $2Kw$.
- [Tres centros bipartito](../avances-2026-12-07/dos-pesos-mixtos/TRES_CENTROS_BIPARTITO.md) deja cambiar de lado al vecino distinguido. La letra de reemplazo carece de obligaciones de color futuras por la separación de pesos.
- [Cuatro marcas en T3, §6](../avances-2026-12-07/dos-pesos-mixtos/CUATRO_SECANTES_LIVIANAS.md) cierra cualquier tamaño para cuatro excepciones. Desde diez puntos la prueba es a mano, hasta nueve se cita C9. No resuelve cinco marcas ni rectas de cuatro o más puntos.
- [Una secante sin cota de longitudes](../avances-2026-12-07/dos-pesos-mixtos/SECANTE_UNICA_LARGA.md) completa las longitudes proporcionales y dominantes de cuatro marcas si hay a lo sumo una secante. Estudiá el reparto de zonas con varias secantes.
- [Cambios sin bipartición](../avances-2026-12-07/dos-pesos-mixtos/TRES_CENTROS_CAMBIOS.md) usa colores por intervalos. El corolario de §3 impide que las igualdades unan dos variables comprometidas en oposiciones. Buscá una elección general de distinguidos.
- [Preparar parejas](../avances-2026-12-07/dos-pesos-mixtos/TRES_CENTROS_PREPARACION.md) evita exigir una bipartición de los vecinos. Una fila con un vecino o ninguno permite reordenar los lados.
- [Cuatro exteriores a una recta dominante](../avances-2026-12-07/dos-pesos-mixtos/CUATRO_EXTERIORES.md) usa dos órdenes de las paredes de u y v para alinear un grupo largo. Si las cuatro marcas tienen rango tres basta m ≥ 6k+4.
- [Mezcla de huecos y bandas](../avances-2026-12-07/dos-pesos-mixtos/MEZCLA_HUECOS_BANDAS.md) deja pendiente la masa despreciable de perfiles pequeños mezclados con los proporcionales.
- En todo diseño de Steiner de pares quedaron cubiertos cuatro puntos de pesos excepcionales arbitrarios. Leé [arco](../avances-2026-12-07/h-salto/ARCO.md) y [recta más un exterior](../avances-2026-12-07/h-salto/STEINER_RECTA.md). Para dos exteriores hay una reducción al final de la segunda nota. Para capas con pesos distintos usá [el pegado de subsistemas](../avances-2026-12-07/h-salto/SUBSISTEMA.md) y las variantes de su revisión.
- Para dos pesos sin recta distinguida empezá por [la cuadrícula](../avances-2026-12-07/dos-pesos-mixtos/RESULTADO.md), [los cuadrados](../avances-2026-12-07/dos-pesos-mixtos/CUATRO.md), [el cierre impar](../avances-2026-12-07/dos-pesos-mixtos/IMPARES.md) y [tres más uno](../avances-2026-12-07/dos-pesos-mixtos/TRES_MAS_UNO.md) ([revisión](../avances-2026-12-07/dos-pesos-mixtos/REVISION_TRES_MAS_UNO.md)). Ya está cubierto tanto todo caso con hasta dos puntos de cada color como todo caso con rectas mixtas $(2,1)$, $(1,2)$ y $(3,1)$ en cualquiera de los dos órdenes de pesos (y el Teorema B conserva la cara heredada de COLORES). Para mezclar $(2,2)$ con $(1,3)$, $(2,1)$ y $(1,2)$ leé [cuadrados y tres chicos](../avances-2026-12-07/dos-pesos-mixtos/CUADRADOS_UNO_TRES.md) ([revisión](../avances-2026-12-07/dos-pesos-mixtos/REVISION_CUADRADOS_UNO_TRES.md)). Vale el Teorema I cuando $K \ge C$ en alguna disposición del Teorema B. Para $K < C$ leé [segmentos](../avances-2026-12-07/dos-pesos-mixtos/SEGMENTOS.md) ([revisión](../avances-2026-12-07/dos-pesos-mixtos/REVISION_SEGMENTOS.md)). El Teorema S reduce el caso a la familia DS′. DS′ falla con $n$ impar: $(5,11,0,10,0,5)$ es un contraejemplo realizable. Para $n$ impar leé [bandas](../avances-2026-12-07/dos-pesos-mixtos/BANDAS.md) ([revisión](../avances-2026-12-07/dos-pesos-mixtos/REVISION_BANDAS.md)). La familia DS″ usa unidades de la cara $F$. El Lema F las da con un punto bueno. La cadena que sigue prueba que DS″ siempre tiene solución con $n$ impar. Para $n$ par sin rectas $(2,1)$ ni $(1,2)$ vale el Teorema P (SEGMENTOS, §8; [revisión](../avances-2026-12-07/dos-pesos-mixtos/REVISION_TEOREMA_P.md)). Para $n$ par con rectas $(2,1)$ o $(1,2)$ vale el Teorema P+ ([nota](../avances-2026-12-07/dos-pesos-mixtos/TEOREMA_P_MAS.md), [revisión](../avances-2026-12-07/dos-pesos-mixtos/REVISION_TEOREMA_P_MAS.md)). Para $n$ impar leé además el Teorema R ([nota](../avances-2026-12-07/dos-pesos-mixtos/TEOREMA_R.md), [revisión](../avances-2026-12-07/dos-pesos-mixtos/REVISION_TEOREMA_R.md)) y el Teorema R′ ([nota](../avances-2026-12-07/dos-pesos-mixtos/TEOREMA_R_PRIMA.md), [revisión](../avances-2026-12-07/dos-pesos-mixtos/REVISION_TEOREMA_R_PRIMA.md)). Reducen casi todo vector al caso par con una columna libre. El resto medido es la holgura $\le 1$ y la familia saturada. Los Teoremas R-es y R-ew ([nota](../avances-2026-12-07/dos-pesos-mixtos/TEOREMA_R_ES.md), [revisión](../avances-2026-12-07/dos-pesos-mixtos/REVISION_TEOREMA_R_ES.md)) cubren esa holgura $\le 1$ con la cadena es o el arreglo ew. El Teorema R-sat ([nota](../avances-2026-12-07/dos-pesos-mixtos/TEOREMA_R_SAT.md), [revisión](../avances-2026-12-07/dos-pesos-mixtos/REVISION_TEOREMA_R_SAT.md)) vale con todo $\delta \ge 0$. Hasta $n = 13$, cubre todo vector del residuo con solución de DS′. Los 36 vectores sin solución de DS′ piden DS″: el Teorema R-sat con bandas los resuelve ([nota](../avances-2026-12-07/dos-pesos-mixtos/TEOREMA_R_SAT_BANDAS.md)). [La franja](../avances-2026-12-07/dos-pesos-mixtos/FRANJA.md) cubre todo $m$ impar $\ge 5$ con $\delta \le p$, para todo $n$ ([revisión](../avances-2026-12-07/dos-pesos-mixtos/REVISION_FRANJA.md)). [El Teorema m par](../avances-2026-12-07/dos-pesos-mixtos/TEOREMA_PAR.md) ([revisión](../avances-2026-12-07/dos-pesos-mixtos/REVISION_TEOREMA_PAR.md)) cubre todo $m$ par, sin hipótesis sobre $G_Q^0$. [El Teorema m impar](../avances-2026-12-07/dos-pesos-mixtos/TEOREMA_IMPAR.md) ([revisión](../avances-2026-12-07/dos-pesos-mixtos/REVISION_TEOREMA_IMPAR.md)) cubre $m$ impar con $\delta > p$. [Las unidades](../avances-2026-12-07/dos-pesos-mixtos/UNIDADES.md) ([revisión](../avances-2026-12-07/dos-pesos-mixtos/REVISION_UNIDADES.md)) cierran el punto 1a con $n$ impar $\ge 5$, $C \ge 1$ y $V_3 \ge 1$. Con $n$ par lo cerraban los Teoremas P y P+. Después queda combinar $(3,1)$, $(2,2)$ y $(1,3)$ simultáneamente (rompiendo la obstrucción módulo 3 en saturación) y generalizar a rectas mixtas de tamaños $(r,s)$ arbitrarios. La pérdida de una recta $(r,s)$ coincide con las rebajas $(r-1-u)w + (s-1-v)a$ (Lema 1 de TRES_MAS_UNO).
- Para la mezcla de $(3,1)$ con $(2,2)$, $(2,1)$ y $(1,2)$ leé [MEZCLA](../avances-2026-12-07/dos-pesos-mixtos/MEZCLA.md), [INDUCCION](../avances-2026-12-07/dos-pesos-mixtos/INDUCCION.md) y [CONO](../avances-2026-12-07/dos-pesos-mixtos/CONO.md), con sus revisiones. Estado al 13 de diciembre:
  - La [mezcla sin pavimento](../avances-2026-12-07/dos-pesos-mixtos/MEZCLA_SIN_PAVIMENTO.md) da Stanley para $2\le m\le12$ y todo $n$, con rectas monocromas de cualquier tamaño. Es un corolario asistido por cómputo. Hereda la parte numérica del Teorema 4. [Revisión](../avances-2026-12-07/dos-pesos-mixtos/REVISION_CARA_COMPLETA_Y_MEZCLA.md).
  - Una consulta externa pidió frenar en $m = 12$. No subas el Teorema 4 a $m = 13$. No lances $m = 14$.
  - El [lema de la cara reservada](../avances-2026-12-07/dos-pesos-mixtos/CARA_RESERVADA.md) da las once unidades de $G_T^0$ en toda realización de los tres vectores de INDUCCION, §5. El corolario da también el patrón de $Q$, incluso con rectas largas, para esos tres vectores. [Revisión del lema](../avances-2026-12-07/dos-pesos-mixtos/REVISION_CARA_RESERVADA.md). [Control independiente de las tres cuadrículas](../avances-2026-12-07/dos-pesos-mixtos/CONTROL_CUADRICULAS_M13.md). No se auditó el resto de la base de $m=13$. Alan decide si se amplía el Teorema 4. No lo amplíes por tu cuenta.
  - [F′ está probada para todo tamaño](../avances-2026-12-07/dos-pesos-mixtos/CARA_COMPLETA.md), con asistencia de cómputo y [revisión independiente](../avances-2026-12-07/dos-pesos-mixtos/REVISION_CARA_COMPLETA.md). Para rectas largas en $Q$, las columnas con $2w$ abajo en una cuadrícula única nunca son consecutivas. Disolvé tantas ternas como esas columnas, construí la cara completa y quitá sus unidades. Separá el eje partido. Los dos testigos partidos con $m=11$ no usan $2w$ abajo en la segunda pieza.
  - Para dos caras del mismo ideal leé [DOS_CARAS_GRANDES](../avances-2026-12-07/dos-pesos-mixtos/DOS_CARAS_GRANDES.md). Con $v\ge200$ hay caracterización exacta y vale C2 sin pavimento con al menos una omisión. En [diez puntos](../avances-2026-12-07/dos-pesos-mixtos/C2_DIEZ.md) falla el enunciado abstracto. El ejemplo exige más presencias que las que pueden pedir dos filas reales. Para tamaños chicos incorporá el presupuesto de presencias y la compatibilidad en la esquina.
  - Los testigos de $m \le 12$ pesan unos 850 MB y están fuera del repo. Sus huellas están en `segmentos/testigos_huellas.txt`.
  - La Conjetura F pide cuadrícula relajada en $R_m(n) \setminus X$ con $n \ge 2m + 1$, para todo $m$. Su inducción en $m$ con blanco $R \setminus X$ no cierra (CONO, §3.5).
  - CONO, §3.6, descarta la inducción por marcos con cualquier blanco. Ningún marco alcanza la familia $D_m$ (Proposición B8). La franja pide el cono. Un bloque hacia el cono la alcanza con $m \le 7$ (Conjetura B10).
  - El cono pide cuatro piezas. Una: una clase $K$ del cono dada por desigualdades, sin (d), con cuadrícula. Dos: (B) dentro del cono; la §3.2 de CONO muestra que los marcos solos no alcanzan. Tres: el paso de la franja con bloques hacia el cono, para todo $m$ (Conjetura B10). Cuatro: el análogo del Lema 3 para la clase nueva, con $n \ge 2m + 4$.
  - Otras salidas: eje1 para todo $m$, más un paso para $C + V > \binom{m - 1}{2}$. O una construcción directa en bloques para todo $m$.
  - Pista sin revisión: de los 144 vectores que resolvió z3 en las bases, 51 parecen no realizables. Una paridad con carga $nm - 1$ descarta 22. Hay que probarla y revisarla.
  - Riesgos abiertos: solo D′ tuvo revisión de otra familia de modelos: es de Codex y la revisaron instancias de Claude. TRES_MAS_UNO, SEGMENTOS, BANDAS, MEZCLA e INDUCCION no la tuvieron. El revisor de INDUCCION es el mismo desde la ronda 3. El PR es enorme.
  - Arranque recomendado por la consulta externa. Primero, la revisión del marco por otra familia de modelos: la lanza Alan con [este pedido](../avances-2026-12-07/dos-pesos-mixtos/paquete/PEDIDO_REVISION.md). Las rectas largas en $Q$ ya se resuelven para toda cuadrícula única. Para el cono permití simultáneamente (R3′) y (R3″). No uses F′ para pedir dos caras de un mismo ideal. Esa conclusión requiere una prueba aparte.
  - Para un lector humano: [el paquete corto](../avances-2026-12-07/dos-pesos-mixtos/paquete/PAQUETE.md), con un verificador mínimo de la base.
- Para GP con dos pesos exteriores separados leé [la reserva de columnas](../avances-2026-12-07/dos-pesos-mixtos/GP.md) y su revisión. El obstáculo es que una pareja de columnas con rebajas AA exige un mismo sufijo y la última debe recibir la cara de la tabla de los exteriores B.
- Para pesos arbitrarios sobre una recta y peso común fuera, leé [RECTA_PERFILES](../avances-2026-12-07/dos-pesos-mixtos/RECTA_PERFILES.md). Con rayos de a lo sumo tres exteriores, basta que los perfiles de los livianos formen una cadena o que todos se repartan en dos cadenas. Vale en particular para $n\le7$ bajo esa cota de rayos. En ocho exteriores hay tres perfiles incomparables. Dos listas con (1) no sirven para ese ejemplo. Se cerró [hasta ocho exteriores](../avances-2026-12-07/dos-pesos-mixtos/OCHO_EXTERIORES.md) en esas hipótesis por otra construcción. El verificador corto controla directamente 219 tablas. La última firma se descarta por paridad.
- Sin cota de rayos, [COLUMNAS_RAYOS](../avances-2026-12-07/dos-pesos-mixtos/COLUMNAS_RAYOS.md) da Stanley con hasta dos columnas no binarias o con las condiciones de saltos de §§1 y 5. Cada centro con algún rayo de tamaño al menos tres aporta una sola columna. Cada recta enteramente exterior de tamaño al menos tres aporta otra. El lema de §3 completa cualquier tramo binario entre estados por flujo y suavizado.
- [PIVOTES_NUEVE](../avances-2026-12-07/dos-pesos-mixtos/PIVOTES_NUEVE.md) repara el fallo realizable de nueve de REVISION_OCHO, §5. Se pueden quitar primero los centros con un único par o una única terna, si los extremos de la pila restante alcanzan. Reagrupá las entradas de las columnas de base cero. La serie solo pide el multiconjunto global de partes positivas, las sumas de fila y el anidamiento.
- Ya se cubrió [hasta nueve exteriores](../avances-2026-12-07/dos-pesos-mixtos/NUEVE_EXTERIORES.md) de peso común y rayos de hasta tres puntos. En la [pared lateral](../avances-2026-12-07/dos-pesos-mixtos/PARED_LATERAL.md), pegá perpendicularmente. Solo importa la primera parte efectiva del primer piso, sin cota de peso total. Las 2.676 tablas tienen comprobación directa. Este avance en $n$ corresponde a una recta de pesos arbitrarios y no modifica el rango del Teorema 4 de la mezcla.
- Para rayos arbitrarios y dos listas leé [SUFIJO_RAYOS](../avances-2026-12-07/dos-pesos-mixtos/SUFIJO_RAYOS.md). La pila D′ en el eje común se detiene antes de los sufijos de partes largas. Cuando cada centro tiene a lo sumo un rayo de tres o más puntos, usá el perfil $(s,s+2b)$.
- En [TRES_GRUPOS](../avances-2026-12-07/dos-pesos-mixtos/TRES_GRUPOS.md) hay tres brazos para tres grupos colineales con secantes que evitan $Q$. La nota exige los órdenes y las caras de su §1. Se pagan también ciertas ternas arcoíris desde las tablas. Quedan pendientes los descuentos sin coincidencias de pesos y las tres caras en geometría exterior arbitraria.
- Para más de dos pesos leé [la inducción por colores](../avances-2026-12-07/dos-pesos-mixtos/COLORES.md), [los escalones](../avances-2026-12-07/dos-pesos-mixtos/ESCALONES.md), [el cubo de tres pesos sin rectas arcoíris](../avances-2026-12-07/dos-pesos-mixtos/CUBO_TRES_PESOS.md) ([revisión](../avances-2026-12-07/dos-pesos-mixtos/REVISION_CUBO_TRES_PESOS.md)) y [la inducción multicolor universal](../avances-2026-12-07/dos-pesos-mixtos/INDUCCION_UNIVERSAL.md) ([revisión](../avances-2026-12-07/dos-pesos-mixtos/REVISION_INDUCCION_UNIVERSAL.md)). Ya está cerrado tanto el caso de tres pesos arbitrarios sin rectas arcoíris (hasta dos puntos por color y extensión $(1,3)$ arriba) como el paso inductivo universal $I(D, b_{\max})$ para cualquier cantidad de colores sin divisibilidad ni cierres, combinando rayos arcoíris $(1, r)$ y rectas $(2,1), (2,2)$ de masa $\le A + 1$ en $T$. Queda superar la cota $a(B) \le A + 1$ en los rayos/pares superiores (en particular $a \nmid b$ en los perfiles densos de `ESCALONES.md`). No presupongas que el último pegado de ESCALONES conserva la cara que requiere COLORES.
- Verificación externa (8 de diciembre): se revisó `wiki.lefttosolve.com/?q=stanley` (59 resultados más búsquedas de `matroid`, `O-sequence`, `pure O-sequence`, `h-vector`, `corank`). No figura la conjetura de Stanley sobre $h$-vectores de matroides ni el caso de corrango 3; sólo aparecen resultados sobre $O$-sucesiones generales (`arxiv-1810.07326`, `arxiv-2210.09447` sobre no log-concavidad de $O$-sucesiones puras, y `mo-514575` de Macaulay).
- Para guardar avances, usá la autoría de Alan Daitch con correo `1319765+alandaitch@users.noreply.github.com`. Commiteá y empujá cada hito verificado solo a la rama indicada. Actualizá el PR con `gh api -X PATCH repos/alandaitch/stanley-corank3/pulls/2 -F body=@archivo`. Revisá que los cambios no contengan rutas locales.

## Documento histórico del 6 de diciembre de 2026

Las conjeturas y tareas de este bloque corresponden al cierre del 6. Para decidir qué sigue abierto prevalecen el índice del 7 y la sección 7.15.
Este archivo no contiene rutas locales. Reemplazá `$R` por la raíz del repositorio y `$W` por el directorio de trabajo con los certificados grandes.

```
Continuá la demostración de la conjetura de Stanley en corrango 3.

Repositorio: https://github.com/alandaitch/stanley-corank3
Rama de trabajo: claude/sesion-2026-11-30. PR abierto: https://github.com/alandaitch/stanley-corank3/pull/2

LEÉ PRIMERO, EN ESTE ORDEN
0. $R/avances-2026-11-30/TRASPASO.md, secciones 7.6, 7.9, 7.10, 7.11, 7.12, 7.13 y 7.14: qué respaldo real tiene cada resultado y cuál es la lectura actual. No cites un resultado sin mirar esas tablas.
1. $R/avances-2026-12-05/cubrimiento/RESULTADO.md: Teorema L5 por cómputo (cubrimiento exacto con z3). Es la base del método.
1y. $R/avances-2026-12-05/un-eje/RESULTADO.md: pilas de 1 eje con 5 puntos (otra IA). Es lo último que se hizo. Su sección 9 no tiene revisión.
1z. $R/avances-2026-12-05/recta-liviana/RESULTADO.md: Teoremas RL5, RL4+ y RL5g (1 eje con anfitriones livianos, hasta 5 puntos fuera de L).
1a. $R/avances-2026-12-05/homogeneo/RESULTADO.md: pesos iguales en R. (F) como proceso de partículas, Teorema RH7 y Conjetura HI.
1b. $R/avances-2026-12-04/w2-fichas/RESULTADO.md, completo. Empezá por 6.11 a 6.16 (pilas de recta fija). Su sección 9 dice qué fue revisado por otra IA y qué no.
2. $R/avances-2026-11-30/herramientas/RESULTADO_4.md, secciones 1 a 3 (Lema de cobertura, Lema de fichas, Teorema T).
3. $R/avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md, secciones 1 y 4 (Teoremas W1 y W2: pelado en 3 ejes).
4. $R/avances-2026-12-02/insercion/RESULTADO.md (Lema de inserción, Teoremas G1, G2 y D).
5. $R/avances-2026-12-02/tropical-lr/RESULTADO.md (arreglos tropicales con un haz).
6. $R/avances-2026-11-30/pg23/w2/RESULTADO.md, sección 7 (Teorema P13-Stanley y su auditoría).

ESTADO AL 6 DE DICIEMBRE DE 2026
- PG(2,3) completo: cerrado por cómputo (Teorema P13-Stanley, 3 ejes). Un verificador exacto, una copia no independiente y un control independiente por muestreo sobre los 10.080 árboles. Falta un segundo verificador total independiente.
- Marco N = L ∪ R con R en posición general (ninguna terna de R colineal). Resultados para todo |R|, todo |L| y todo patrón de fusiones:
  * Teoremas T, G1, G2, D: fichas de mismo orden. Valen para todo peso de L, con pocas fusiones o fusiones disjuntas.
  * Lema N: con pesos de L separados y todas las posiciones presentes, la pila (P1) existe si y solo si (F) tiene solución.
  * Teorema RP: L pesado, se borra primero.
  * Teorema H2: a lo sumo dos puntos de L con peso distinto de 1. Teorema LU: L de peso uniforme. Teorema RS. Lema de lados.
  * Teorema CW y Teorema HX': cadenas de pelado W1 por dos ejes sobre una pila H2 (3 ejes, Stanley). Mirá en la nota, sección 9, si su revisión terminó.
  * Pilas de recta fija (5 de diciembre): pilas (P1) donde los puntos de L guardan un orden fijo omega. Lema de núcleos, criterio exacto, Lema NI y Teorema gamma (R empatado o sin diferencias chicas). Revisados por otra IA.
  * Teorema SEP (5 de diciembre): pesos separados, con hipótesis por recta. Vale para todo matroide simple de rango 3. Revisado por otra IA.
    Es una variante del Teorema 3 (RESULTADO.md de la raíz) y del Corolario B2 (28 de noviembre), no un régimen nuevo.
- Conjetura GP: Stanley para todo N = L ∪ R con R en posición general. Solo evidencia, pero fuerte: en 3.400 instancias de un censo y 4.500 de una búsqueda de contraejemplos,
  siempre hay pila de recta fija (1 eje), cadena CW o cadena CWR (3 ejes). Ninguna necesita el buscador exhaustivo.
- |N \ L| <= 5: CERRADO POR CÓMPUTO el 5 de diciembre (Teorema L5): 24.116 cámaras cubiertas con z3, con regiones exactas. Mirá en TRASPASO 7.11 qué respaldo tiene
  y si la verificación independiente de los certificados terminó. Usa 3 ejes: es Stanley, no la Conjetura A literal.
- Hasta 10 puntos (10 clases de paralelismo) ya estaba cerrado, en 1 eje, por el Teorema D del 30 de noviembre (README, "Ten parallel classes").
  El cubrimiento del 5 de diciembre lo vuelve a probar hasta 9 puntos con otro método: es un control cruzado, no un resultado nuevo.
- Fuera de eso, con 11 puntos o más están cerrados: toda restricción de PG(2,3) (Teoremas P11, P12 y P13-Stanley), el hiperóvalo de PG(2,4) con una recta exterior, y todo N con una recta que deja a lo sumo 5 puntos fuera.
- Pesos iguales en R (5 de diciembre, tarde): con todos los pesos de R iguales, (F) es un entrelazado de conjuntos (patrón de Gelfand-Tsetlin)
  y un proceso de partículas con exclusión. Exhaustivo hasta |R| = 7: siempre hay solución (Teorema RH7, 1 eje, todo peso de L).
  Con |R| <= 6 un punto de R puede pesar distinto; con 7 puntos eso falla en 105 casos. Conjetura HI: vale para todo |R|. Sin prueba.
  La revisión independiente terminó: pruebas correctas, conteos repetidos. Otra IA probó HI en tres familias infinitas (sumas enteras, sumas en Z_n, Z_2^n)
  y no halló prueba general ni contraejemplo (homogeneo/prueba_HI_INFORME.md). Respaldo exacto: TRASPASO 7.12.
- Recta liviana (5 de diciembre, noche): con |N \ L| <= 5 y cada anfitrión (punto de L sobre una recta de R) a lo sumo tan pesado como cada punto de R,
  hay pila de recta fija en 1 eje (Teorema RL5, por cómputo, verificado con el verificador de otra IA). Prueba las Conjeturas RL y RLomega para |R| <= 5.
  Con 4 puntos alcanza comparar contra el segundo punto más pesado de R; con 5 en posición general, contra el tercero. Más débil que eso es falso (instancias certificadas).
- Conjetura A literal con 5 puntos en posición general (6 de diciembre, otra IA): con dos familias nuevas de 1 eje queda abierta UNA sola cámara
  (gp5 175 01243). Ver TRASPASO 7.14 y avances-2026-12-05/un-eje/RESULTADO.md. La primera ronda tiene revisión independiente; la segunda (su sección 9) no.
  TAREA CERCANA (la más barata y de más valor): cerrar esa cámara, hacer revisar la segunda ronda, terminar las ternas colineales (c3a y c3b, a medio hacer)
  y extender a puntos libres. Resultado: Conjetura A literal para todo N con a lo sumo 5 puntos fuera de L.
- La Conjetura A literal (1 eje) en PG(2,3) completo sigue abierta. El caso general sigue abierto.

ANTES DE LLAMAR "NUEVO" A UN RESULTADO
Buscá sus palabras clave en README.md, RESULTADO.md de la raíz y WEIGHTED_RESULTS.md. El repositorio tiene decenas de teoremas de varias IAs.
El 5 de diciembre se presentaron como nuevos dos resultados que ya estaban y hubo que corregir.

TAREAS, EN ORDEN
0. El Teorema L5 ya tiene verificación independiente completa (verificador_indep.py, de otra IA, en avances-2026-12-05/cubrimiento/). No la repitas salvo que cambies algo.
   Los certificados se recrean con empaquetar.py.
1. PROBAR LA CONJETURA GP (nota, secciones 6.9 y 6.16). Es el objetivo con más evidencia y más alcance.
   - Los sondeos dicen: pila de recta fija o familia CW, siempre. La recta fija falla solo con puntos de L pesados y separados; ahí sirve CW.
   - Paso 1: probar la Conjetura RLomega (nota, 6.14): con L liviano existe un orden omega. YA VALE PARA |R| <= 5 (Teorema RL5, recta-liviana/RESULTADO.md).
     Con 6 puntos: 600 cámaras de muestra (mirá el resultado en esa nota) y un barrido completo posible con 244.134 corridas (TRASPASO 7.13, punto 1). Programa: recta_fija.py (búsqueda local; halla omega en milésimas de segundo).
     Herramientas: criterio exacto (6.12), Lema NI (6.12 bis), Teorema gamma (6.13) y las ideas de la sección 7: evento malo con flujos, casi empates, cebolla.
     Empezá por el régimen "cada punto de R pesa al menos a(L)". Ninguna regla simple para omega sirvió siempre; la mejor fue "último uso" con desempate por peso (6.14).
   - Paso 2: probar la dicotomía "si ningún omega sirve, hay certificado CW". El Lema N da el extremo de L separado.
   - Paso 3: unir las familias (CWomega): pelar los puntos pesados de L con W1 y usar recta fija para el resto. El Teorema CW' admite cualquier pila (P1) como base.
   - Camino A: probar la Conjetura RL (nota, 6.6) y usar esa pila como base en lugar de H2.
   - Camino C (el más prometedor, nota 6.10): cadenas que empiezan con los puntos pesados de R, como pila de 1 eje con la clase que muere al final,
     y siguen con puntos de L pelados. Buscador: cadenas_wr.py (familia CWR). En el régimen difícil deja 5 de 600 instancias para el buscador exhaustivo.
     Falta: escribir CWR como teorema, hacerlo revisar, y admitir más de dos escalas (puntos de R y de L alternados por peso).
   - Leé gp_ag_INFORME.md (Teoremas RS1 y CW' de otra IA, ya revisados; hay correcciones al principio del informe).
   - Camino B: base más general, el Lema de lados con H ordenado y fichas libres que eligen hueco, más las dos cadenas de pelado.
     Programá esa búsqueda (son cuentas, sin buscador exhaustivo) y repetí los sondeos. Si cubre todo, buscá la regla de elección.
   - Los sondeos ya cubren R con 4 a 7 puntos, fusiones de 3 rectas y posiciones ausentes (sondeo_general.py). Ampliá a pesos grandes y a k >= 8.
     Programas: cadenas_w.py (buscador de CW), sondeo_general.py, tres_intermedios.py.
1bis. PROBAR LA CONJETURA HI (avances-2026-12-05/homogeneo/RESULTADO.md, secciones 6 y 9). Es un problema combinatorio autónomo:
   toda partición de los pares de k puntos en emparejamientos tiene un orden de los puntos y un orden de los bloques con entrelazado.
   Herramientas probadas: Lema I (etapas en intervalos), Lema D (agregar un punto delante), Lema U y Lema J (prueba_HI_INFORME.md), simetría de inversión.
   No uses "cualquier punto puede ir primero": es falso con 7 puntos. Conjetura chica abierta: con a lo sumo 2 pares fusionados por punto, todo orden sirve.
   Programas: particulas.py (decide un orden sigma de forma completa), buscar_sigma.py (búsqueda dirigida de sigma), exhaustivo7.py.
   Si sale, da la Conjetura A literal para R en posición general con pesos iguales, todo |R| y todo peso de L.
   Después: pesos casi iguales, donde sigma queda fijado. Ahí (F) es un proceso de paquetes con capacidades (Observación PQ) más condiciones de dominancia.
2. TERNAS COLINEALES EN R (con 5 puntos ya está cubierto por el Teorema L5). La recta fija se define igual sin posición general: una clase lleva varias fichas (recta_fija_pg23.py).
   En subconfiguraciones de PG(2,3) con pesos chicos casi siempre hay pila (P1), y recta fija hasta |R| = 5. Llevar el Lema NI y el criterio exacto a ese caso.
   Modelo previo: Teorema L4, Caso 1, de herramientas/RESULTADO_2.md.
3. HACER REVISAR lo que no tiene revisión de otra IA: insercion/gp5_4_INFORME.md (Lemas QF, EU, EP y Teorema G) y, si falta, las secciones 6.6 bis a 6.8 de la nota.
4. P13: segundo verificador total independiente, que calcule las paredes desde las losas.
   Otra vía: una segunda prueba con el cubrimiento exacto. Hace falta el motor general de pelado (avances-2026-12-05/cubrimiento/pelado_general.py,
   validez ya controlada; falta la búsqueda de sucesiones). Con las familias actuales PG(2,3) no cierra: hay que pelar puntos de R. Ver TRASPASO 7.11, punto 4.
4b. ESCALAR EL CUBRIMIENTO: 11 puntos. Con el motor general y un programa compilado. El método por órdenes de pesos del 30 de noviembre pedía cerca de 10^7 segundos de núcleo.
5. IDEAS SIN VERIFICAR (nota, sección 7): Lema de mezcla con (NA) y (ND); arreglos tropicales numéricos con copias separadas.

LO QUE YA SE PROBÓ Y NO FUNCIONA
- Certificados que no usan los pesos de L, más allá de (F): fichas con pelado W2 de puntos de fusión y variante "dos finales". No agregan ninguna cámara (nota, sección 4).
- Insertar un punto privado en los tres núcleos malos con fusiones triples: quedan órdenes sin fila insertable (insercion, sección 9).
- Pilas (P1) solas para gp5 4: hay pesos sin pila (P1) (nota, 2.3).
- Reglas simples para el orden omega de la recta fija (por peso, por primera o última etapa de uso): ninguna sirve siempre (nota, 6.14).
- Cubrimiento con conos (una pareja fija por corte): no cerró gp5 4 con más de 800 conos. Con regiones exactas cierra con 31 a 61 construcciones.
- Barrido completo con 6 puntos fuera de L y anfitriones explícitos: 14.578.423 corridas. No es viable sin la reducción de anfitriones ausentes.
- Pesos iguales en R: órdenes sigma al azar (con 12 puntos casi ninguno sirve); crecer sigma de atrás hacia adelante sin retroceso (hay sufijos válidos sin extensión);
  disparar lugares de forma voraz (el juego no es confluente); obligar el primer punto con 7 puntos (falla en 105 casos); el mismo entrelazado con ternas colineales
  (no existe en el plano afín de orden 3). Ver homogeneo/RESULTADO.md, sección 7.
- Dejar una corrida sin tope de tiempo: cadenas_wr.certificado_cwr con k = 6 puede tardar horas. Usá siempre signal.alarm o un tope propio.

REGLAS
- Empujá solo a la rama de trabajo. Nunca a main. Commiteá después de cada hito verificado.
- Firmá los commits como Alan Daitch <1319765+alandaitch@users.noreply.github.com>.
- Actualizá el PR con: gh api -X PATCH repos/alandaitch/stanley-corank3/pulls/2 -F body=@archivo
- Nunca subas rutas locales. Usá $R y $W. Dejá los .jsonl grandes fuera del repo, con sus SHA-256 en huellas.txt.
- Pasá el cómputo pesado por: python3 ~/skills-compartidos/compartido/cola.py --gb N --nombre X -- comando
- El buscador exhaustivo de pilas (P1) (insercion/gp5_4_ag_buscar.py) puede tardar horas con pesos medianos en L. Usalo con tope de tiempo.
- Exigí verificación independiente para cada resultado: otro autor, otra arquitectura, otra lectura de las condiciones. Un control que recibe las definiciones del autor solo verifica esas definiciones.
- Para cada certificado en 3 ejes, armá el ideal completo y controlá ideal de orden, pureza y conteo contra la fórmula de h.
- Distinguí siempre Stanley (3 ejes) de Conjetura A literal (1 eje).
- Escribí en español, frases cortas, y marcá que ningún humano revisó el texto.
```
