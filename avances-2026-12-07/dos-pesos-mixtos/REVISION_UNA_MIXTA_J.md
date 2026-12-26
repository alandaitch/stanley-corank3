# Revisión de Una mixta y permanentes del color con suelta

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen favorable en las dos rondas.** Revisé [Una mixta J](UNA_MIXTA_J.md) por lectura y reconstrucción de las cuentas, sin mirar programas del autor ni efectuar búsquedas de ejemplos por máquina. Usé como lemas las entradas citadas y los calendarios numéricos en los casos identificados abajo. En particular, el texto de Dos tramos que se usa en §5 está disponible en la carpeta de la serie y coincide en su argumento matemático con el borrador local del lema.

## Rondas y supuestos

En la primera ronda se suponía que el equilibrio daba máximo uno. En la segunda se pide directamente $0<Z\le a$. Aprobé el cambio. Si $T$ tiene $2p_T+1$ letras, cada centro admite como máximo $p_T$ parejas puras de ese color, cualquiera que sea su número de mixtas. Eso da $U_T\le ap_T$. La cuenta $2(U_i+P_i)+Z\le ab_i$ da las otras dos cotas inferiores tras sustituir $Z=a-d$. Da también $q\le p_J$, usando $Z>0$ y $b_J=2p_J+2$. Los pares de $A$ dan $3F+m_T+m_J\le Da/2$. En particular $D\ge0$ y $a\ge3$. Todo el resto conserva su alcance al retirar el equilibrio.

El contacto inicial existe en ambas orientaciones de los colores. Para $J=B$ se tienen $b-1=2p_J+1\ge3$ y $c-1=2p_T$, suficientes para Triple desigual con $s=1$. Para $J=C$ se lee Entrada desigual en el sentido inverso. Si $p_T=0$, queda un solo punto de $T$ y se omite la pareja exterior. Abrir $X$ con $J_4$ hacia $J_3$ no modifica el orden de las letras. Cada nueva llegada ocupa una posición fija. El inicio con todas las parejas puras posibles y sus aperturas permite los cierres elegidos de la fila sin llegadas.

## Recuperación y posibles conflictos

En $T$ se bastan $g_T=\min(m_T,\lfloor d/2\rfloor)$ pagos sobre la liberada porque
$$
 ap_T-(m_T-g_T)\ge U_T .
$$
Con $p_T=0$ todos los pagos caen en esa letra. Si se usa auxiliar, el tramo puede cobrar sobre una mitad de la pareja exterior y el auxiliar en la otra, incluso en la misma fila. Se pierde a lo sumo un lugar puro por cada cobro fuera de la liberada.

En $J$, la primera orientación del permanente deja $J_1J_2$ en $a-v$ filas y $J_3J_4$ en $\min(v,d)+(d-w)_+$ filas. Son cierres simultáneos permitidos si no llegó ninguna letra y la mixta está abierta. Con ambas llegadas, si se pide $J_1$ para el tramo, se redirigen $A_v,A_w$ hacia $J_2,J_3$ y solo se sacrifica eventualmente $J_3J_4$. Con cero o una llegada, el único sacrificio es $J_1J_2$. Para $d\le v$ basta $v\le\lfloor a/2\rfloor$, y a partir de $d=v$ la oferta es al menos $a$. Omitir un pago en la última fila por exceso uno no perjudica esa cota. El préstamo excepcional de una capacidad libre sin otro permanente tampoco necesita omisión.

En el caso de puros excesos dos, las dos llegadas deben poder tocarse. La segunda orientación da $a-3$ cierres de $J_1J_2$ antes de la llegada menor, dos filas de doble cobro, y en la última $AA$ con $J_1J_2$ y eventualmente $J_3J_4$. Hay $a-4+4=a$ cobros permanentes y $a-2+\mathbf1_{d>0}$ cierres puros antes de cobrar en $J_1$. Basta desde $a=5$, también para $d=0$ y $d=a-1$. No se cobra dos veces sobre una letra aun con el tramo en la última fila.

## Control de los repartos

- **Cero y una.** En cero no queda demanda y hay una pareja complementaria por cada permanente. En una, $h\ge2$. El préstamo deja $h-m_J-2f\ge m_T$ libre y su suma previa es $a+m_J+2f$. Para $f>0$ se requiere $h\ge3$, de modo que queda otro permanente para recuperar. Si $q=1$, $h=2$ y $f=0$. Los dos extremos $m_J+2f=0,h$ dejan a lo sumo un tramo con pagos.
- **Dos.** Con ambos residuos nulos las capacidades centrales alcanzan. En los demás casos, tras quitar $w,v$, los excesos suman $a-w-v$ y los unos sucesivos admiten la transposición. Para $S=a-m-n$ la pérdida en esa suma es cero o uno, salvo $m=1,n=0$ con pérdida dos y $S$ par. En esa excepción $S=4$ da una pareja y $S\ge6$ da al menos $\lfloor S/3\rfloor$. Si solo hay doses, $w+v=3$, se retiraron $1,2$ y quedó el par $a-1,3$.
- **Tres con $m<h$.** El extremo $m=2n-2$ funciona porque $n+f=h+\lfloor(2n-m)/3\rfloor$. Los $n$ pagos y las parejas internas caben por separado. En la rama de préstamo se tiene $p+2f<a$ para $p=m_J$ porque $p<2m_T$. Se tiene también $2\le f<h$, $h\ge4$. Quedan distintas las dos capacidades del préstamo, sus complementarias y $h$, con el incremento simultáneo de una unidad en caso de coincidencia con el centro. Esa modificación deja $f-1$ cierres en las complementarias y uno en el préstamo. Queda otro permanente para recuperar.
- **Tres con $n<h\le m$.** Verifiqué la aplicación de Cuatro capacidades, §4, incluso $m=h$, $n=0,1$ y $3h-m-n=3$. Si se omite el pago final del mayor por un $AA$, tiene al menos $\min(m,d-1)$ pagos tardíos para $d>0$, suficientes al ser $m\ge h$. Si el menor solo paga en 2, los valores $d=0,1$ no piden pagos tardíos. Si todos los excesos finales son dos, no hubo transposición. En el índice $h-2$ ello implica $h-2<a-m'$, o sea $m'=h+1$. El alto $a-1$ permanece y su pareja es 3.
- **Tres con $n=h$.** Para $m>h$ los unos dan $\lfloor(a-m-1)/2\rfloor\ge\lfloor(a-m)/3\rfloor$ parejas. En el empate se cuenta además el cierre de la capacidad 1 con la de $h+1$, que cobra en $2,\ldots,h+1$. En ambos casos queda un exceso cero o uno, aun para $h=3$.
- **Tres con $n>h$.** La retirada de $m_J,h,r$ es válida para $1\le r\le u\le h-1$, incluidos $r=u$ y $u=h-1$. Los índices de exceso uno son exactamente $r,\ldots,u-1$. Dan $\lfloor(u-r)/2\rfloor\ge f$ cierres y queda el permanente para recuperar. Como $m_T>h$ hay pareja exterior y los $h$ pagos de su tramo permiten los $g_T$ tardíos. El auxiliar de capacidad $r$ puede cobrar simultáneamente.
- **Cuatro.** La única exigencia temporal en el caso ordinario es la del color $T$, que queda cubierta por el mayor o por la selección de impares del menor con $b_0=\min(n,\lfloor d/2\rfloor)$ de Cuatro capacidades, §6. En el doble máximo $f=0$ y el auxiliar exterior de $T$ tiene sitio.
- **Cinco.** En las ramas de Cinco finales, §2, se pagan los residuos en sus últimas filas. En la restante, $h\ge4$, $2\le f<h$ y $2n-m\ge h+3$ implican $m+2f\le3h$. Por tanto el auxiliar de $T$ dispone de $2h-2f\ge m_T-h$ filas después de apartar sus cierres internos. El otro color solo pide el extremo de $J_1$.
- **Desde seis.** Dos tramos ofrece pagos de a uno por fila y tramo con el único auxiliar posible en el doble máximo. Se asigna a $T$, con $p_T\ge1$ allí. Para $J$ se marca demanda tardía cero, de modo que siempre sirve $J_1$. Si falta el temprano de $T$, la cota de (1) satisface la hipótesis de ese calendario.

Las capacidades que se trasponen se eligen antes de poner las letras. La apertura de cierres internos sobrantes conserva las omisiones necesarias para la cuenta de los $P_i$. Las ofertas puras son compatibles con esas aperturas, aun en la fila inicial y en la última. La identidad y la pureza siguen de la pila virtual indicada en el borrador. No encontré un caso pendiente en el intervalo enunciado.
