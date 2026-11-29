# Intentos que no salieron

Fecha: 28 de noviembre de 2026. Carpeta: `avances-2026-11-28/m-arriba/`.
`DG` abrevia `avances-2026-11-28/dprima-grueso`. `INF` abrevia `continuacion-2026-11-27/informe.md`.

| Intento | Qué pasó |
|---|---|
| Probar M↑ completa. | No salió. Probé dos familias (Teorema H y Corolario H.2). El caso $\sigma>0$ con unidades no colineales queda abierto. |
| Un ladrillo de haz por unidad como exigencia (idea de `DG/INTENTOS.md`). | Sobra. El conteo sólo usa las sumas por nivel $R^U_c$ de las pistas. Eso es el Teorema P. |
| Algoritmo H (cadenas de haz) como regla universal. | **Falso.** Falla en 49 de 4.546 instancias del catálogo. Todas tienen $u_0\ge3$. Cada cadena de haz pone su recta más larga en el piso uno. |
| Cadenas de haz para todos los puntos de $L_0$, también los dobles. | Falla en el plano proyectivo. En el piso dos piden $q^2-1$ unidades y hay $q^2-2$. |
| Teorema H sin (H2), para una unidad en $L_0$ máxima. | No salió. El Lema H4 cobra hasta $J_E$ a cada reserva de haz. En un plano proyectivo con una unidad, (H2) falla y el algoritmo funciona. Falta una cuenta más fina. |
| Usar el Lema 9.2′ de `PU` sobre un tablero reducido. | Las filas de haz dejan un tablero no estándar. Mandar toda etiqueta de haz a una fila completa lo arregla, pero gasta $Z_U\cdot x$ de área. La hipótesis (H3) del lema queda inalcanzable. |
| Marcar partes de la pila D′ de $S$ sin pistas fijas. | Las marcas pueden saltar entre partes vecinas. Un salto hacia la izquierda sirve antes de la última parte afectada. Un salto hacia la derecha sirve después. No armé una regla completa con prueba. |
| Sistema de pistas para toda geometría con unidades en $L_0$. | **Falso** con $a_0=0$: `contraejemplo_pistas.json`. Con $u_0\ge1$ y $a_0\ge1$ no hallé fallas en 6.826 instancias. |
| Pistas voraces (variantes B y C) con prueba. | Funcionan en 8.140 de 8.146 instancias junto con A. No tienen prueba. Con ellas la primera ronda de D′ no ofrece $x$ y el Lema H3 pierde su base. |
| Las 6 fallas de A, B y C ($a_0=0$, $u_0\ge7$). | En una ($n=21$) no existe ningún sistema de pistas: hacen falta cinco filas y hay cuatro. El MILP sí halla una pila toda gruesa, verificada contra $h$. En otra ($x=12$) existe un sistema de pistas que la regla voraz no encuentra. |
| Piso fino real abajo con una recta larga por la unidad exterior. | El bloque fino $w-1$ necesita encima una parte gruesa que cubra $w-2$. La pista de haz de $u$ cubre la recta por $z$ y $u$. Para las rectas pares por $z$ hace falta un ladrillo propio en el primer piso grueso. D′ sólo garantiza uno: el de la primera cadena. La alineación exige además rellenos con paridad correcta. No lo cerré. |
| Caso (b) del Lema σ0 con recta terminal máxima. | No hay anclas: las unidades están fuera de $L_0$. Tomar $L_1$ como recta terminal lo reduce al caso (a). Eso basta para Stanley, no para M↑ literal. |

Ninguna obstrucción de esta tabla es un contraejemplo a Stanley.

## Segunda ronda (29 de noviembre de 2026)

| Intento | Qué pasó |
|---|---|
| Conjetura P↑. | **Falsa.** Contraejemplo de la revisión en $\mathrm{PG}(2,7)$. El sistema de pistas es demasiado rígido: cada unidad ancla una pista en una fila completa. |
| Marcas libres sobre un solo D′ (`v1.py`): cada aparición de ladrillo elige paridad. | Resuelve el contraejemplo, pero falla en 5 de 1.082 instancias del catálogo y en muchas al azar con $u_0=1$. Las marcas quedan mal repartidas por piso y sobran unos forzados. Lo reemplazó el sistema bicolor. |
| Un solo proceso D′ sobre filas unitarias con demandas $R^T_i$ de `DG`. | No sirve tal cual. Los ladrillos bajarían de a uno y dejarían bolsillos impares. Con pocas rectas impares no hay unos para absorberlos. Las etiquetas deben ir de a pares: eso es el sistema bicolor. |
| Probar la terminación del D′ bicolor (Conjetura B). | No salió. El segundo proceso puede empezar sin filas completas y el Lema 3 de `INF` pierde su primera ronda. La cuenta de reservas del Lema 2 da un término cruzado $J_OJ_E$ que la desigualdad geométrica no cubre: la forma cruda falla en 50 de 5.557 instancias. |
| Teorema tipo H para `OE` con hipótesis numéricas. | Posible, pero pide que el proceso impar deje $2J_E+2$ filas completas. Eso equivale a muchos dobles en $L_0$. No mejora el Teorema H de modo claro. No lo escribí. |
| Dividir el tablero en dos tableros estándar, uno por color. | No hay dos escaleras: hay una fila fina de cada longitud. |
| Un proceso D′ único con niveles de los dos colores ordenados por necesidad. | El descenso entre niveles del mismo color baja más rápido cuando hay niveles del otro color en el medio. No lo cerré. |
| Pisos finos sólo de arena (Teorema Q) como receta universal. | Alcanza en 3.060 de 3.391 perfiles con $b'<0$. Falla cuando la demanda gruesa no cabe en menos pisos. Hacen falta bloques finos grandes. |
| Dos contracciones reales seguidas como pisos finos ($H$ par, $\sigma>0$). | No anidan: los bloques de la primera no quedan bajo partes de la segunda. Usé otra recta terminal para tener un solo piso fino. |
| Regla única para elegir los pasos finos. | No la hallé. Uso cuatro recetas. La receta numérica con un bloque grande por color falla si hacen falta dos bloques grandes del mismo color; allí sirve la receta de haz o cadenas propias. |
| Cadenas en escalera para todas las rectas (cada recta su cadena). | No caben: el piso uno recibe el primer ladrillo de todas las rectas. D′ funciona porque encadena rectas en el tiempo. |
| Desigualdad (F3) como análogo bicolor de (2): $S\ge\lfloor x/2\rfloor+\binom{J_O+1}2+\binom{J_E+1}2$. | **Falsa.** Vale en 5.557 instancias al azar y falla en $\mathrm{AG}(2,7)$ menos una recta (`redes.py`): $S=52<57$. El D′ bicolor termina igual. La ruta «Lema 2 de `INF` más una desigualdad geométrica» no alcanza. |
| Conjetura B para los dos casos del Lema σ0. | **Falsa** en el caso (b): con las unidades en otra recta, `OE` falla en 10 de 1.900 instancias al azar. Otra estrategia sirve. La dejé sólo para unidades en $L_0$. |
| Probar la Conjetura B con el perfil a medias de `dos-capas`. | Sale sólo el proceso par (Proposición 15.1). El proceso impar bicolor no es un perfil fino: su base es media fila. Colorear las cadenas del D′ a medias pide celdas libres piso por piso (F5); eso es **falso** en 3 de 5.557 instancias. Falta la cota (F6). |
| Redondear la solución real del Lema R a un sistema bicolor entero. | No lo logré. Umbrales comunes conservan la monotonía pero no las sumas por nivel. |
