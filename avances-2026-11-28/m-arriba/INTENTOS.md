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
