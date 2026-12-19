# Revisión independiente de cinco capacidades

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen favorable con el alcance local del borrador.** Revisé [Cinco finales](CINCO_FINALES.md) en papel, sin consultar código del autor. Verifiqué el calendario, los pagos auxiliares y su interacción con la conversión de las mixtas. La recuperación adicional de parejas puras para $s=1$ y el caso de llegada de una capacidad permanente durante la conversión son pasos externos, tal como indica el último párrafo del lema.

## Ronda 1. Demanda, disponibilidad y redondeo

De $D=5$ se obtiene $a=2h$ y $q_B+q_C=h-3$, por lo que $h\ge3$. Cada conjunto simétrico elegido consta del centro y dos pares complementarios. Quedan exactamente los pares complementarios que necesitan los permanentes. Las cinco capacidades suman $5h$ y dejan $S=5h-E$ disponibilidades tras pagar. Al retirar una letra exterior por pago, quedan segmentos consecutivos. El número de filas impares de un tramo pasa de $O$ a $O+z-2u$ si se paga en $z$ filas, de ellas $u$ impares. Por tanto la condición sobre la oferta entera $G=(S-L_M-L_N)/2$ es $3G+2\ge S$, equivalente a (1).

Para $s=1$ se eligen $g_i$ pagos tardíos entre las filas de $[1,z]$ que están en $[1,d]$. Caben por $g_i\le\min(z,\lfloor d/2\rfloor)$. Si falta el extremo temprano, la hipótesis obliga a que todas las filas de pago estén disponibles en el tardío. Para $s\ge2$ un pago forzado en $d>z$ sustituye uno anterior en la numeración inversa. La exigencia se plantea solo cuando la capacidad está en ese tramo, de modo que la fila existe. Si $d\le z$ ya se la estaba usando.

Con $m=n=0$ se puede elegir el tramo a efectos del recuento. En la aplicación de caída directa conviene usar el de $C$, como dispone la regla del borrador para $m_B=0$. Así ninguna llegada del núcleo se produce a la izquierda de las dos mixtas.

## Ronda 2. Repartos sin auxiliar

- Si $n=0$, las cinco capacidades extremas y central tienen impares $1,[3,h],2h-1$. Si $m\ge2$ omitir la fila 2 en una sustitución conserva al menos $\min(m,h)-1$ impares. Para $m\le1$ no se exige ninguna por esta cota. La desigualdad $3(|h-m|+2)\le5h-m+4$ vale si $m\le h$ por $h+m\ge1$ y si $m>h$ por $m\le2h-1$.
- Si $1\le n\le m\le h$, el tramo de una letra deja $h-m$ impares. El otro tiene dos filas impares, la 2 y la $2h-1$. La cota sin reservar ninguna da (1) para $2n-m\le h-1$. Solo queda $m=n=h$. Se preserva el pago en la fila 2, incluso si se sustituye otro. El ahorro de dos basta.
- Con $m>h$, $n\le h$, $E\le2h$, la elección de $x$ deja $1\le2h-x\le h-2$, luego no colisiona con las otras tres capacidades del segundo tramo. La suma alternada de estas cuatro es $x-h$. La cota $E-h+2(x-m)$ da (1) para $x=m$ o $E\le2h-1$. En el extremo restante $m=h+1$, $n=h-1$, $x=h+2$ y la fila $h-1$ del segundo tramo tiene tres letras. Puede conservarse porque $n\ge2$.
- Con $m>h$, $n\le h$, $E\ge2h+1$, el tramo de tres letras solo tiene una fila positiva par, la $h$. Se obtiene $L_M+L_N\le3h-E+2$, suficiente exactamente por $E\ge2h+1$.
- Con $h<n\le2h-2$ y $2n-m\le h+2$, las capacidades $n,h,2h-n$ son distintas entre sí y de las extremas. En este segundo tramo se paga en todas las filas y las sobrantes impares suman $n-h$. Con $L_M\le2h-m$, la condición (1) se reduce a la hipótesis $2n-m\le h+2$.

Las excepciones donde se conserva el pago de una fila impar permiten la sustitución por $d$ porque se puede quitar otra fila. Las elecciones restantes están justificadas con cotas independientes de la fila que se sustituya.

## Ronda 3. Dos demandas grandes

Si $2n-m\ge h+3$, entonces $n\ge h+3$ y $h\ge4$. Como $2n\le E\le4h-2$, se obtiene $2\le f\le h-2$. La igualdad $n+f-2h=\lfloor(2n-m-h)/3\rfloor$ garantiza $n>H$ con $H=2h-f$. Además $n+2f\le3h$ por $h+n\le2m$, que garantiza $n-h\le H-f$. La única demanda máxima doble que no entra en esta rama es $h=3$, $m=n=5$. Allí $f=1$, $v=2$, $H=4$, $n-h=2\le3=H-f$.

Las cinco capacidades $1,2h-1,h,v,H$ son distintas incluso en el caso límite. El tramo del primer color puede pagar sus $m$ veces sin usar ninguna capacidad interna. El segundo paga siempre en las $h$ filas ordinarias. En el auxiliar se pueden reservar $f$ activaciones en $[1,f]$ porque $f\le v$. Queda $[f+1,H]$, con longitud suficiente para $n-h$ pagos y con la fila $h$ dentro. Los dos puestos auxiliares admiten el orden descrito porque la letra de capacidad $H$ puede permanecer adyacente a la inferior y las dos superiores siguen siendo contiguas.

Si $R_i\ge2$, el auxiliar toca la mitad exterior de una pareja y el tramo ordinario su mitad interior. Pueden pagar a la vez. Para $s=1$ los $g_i$ pagos tardíos caben en las $h$ filas ordinarias ya que $g_i\le\min(d,h)$. Solo los otros $n-g_i$ pagos pueden costar parejas puras. Para $s\ge2$ el consumo puro es a lo sumo $n$ antes del ajuste de la conversión.

Si $R_i=0$, el caso $s=1$ queda excluido por $n>h$. En el otro caso $d\ge n>H>h$. Las dos letras liberadas ya están presentes antes de la primera inserción auxiliar. El extremo exterior paga desde el tramo y el interior desde el auxiliar, situado entre ambas parejas liberadas. Aun sin contar ninguna de las últimas $H$ filas, quedan al menos $d-H\ge d-n$ oportunidades. No se necesita trasladar una letra a través de una pareja cerrada.

## Ronda 4. El corte de la conversión

Si la llegada se hace a la derecha de $XX$, la frontera entre $BB$ y $CC$ sirve al corte interior viejo con avance $\beta-\gamma$. Si se hace a la izquierda, el corte tras la primera $B$ queda a distancia $\alpha-\gamma$ del antiguo. Para conservarlo se paga con esa $B$ o se abre la pareja de las dos $B$ liberadas.

En la rama auxiliar con $B$ como segundo color, si entra la capacidad $h$ o $v$ durante la conversión, la letra ordinaria de capacidad $h$ ya se puede emplear con la primera $B$ liberada. Si entra la capacidad $H$, el tramo ordinario está todavía vacío. La apertura indicada cuesta una pareja pura. La fila $h$ es posterior en el orden de inserción y está reservada para dos pagos sobre la misma pareja exterior, uno por cada mitad. Estos dos pagos consumen una sola pareja, recuperando la unidad. Si falta la pareja exterior, $d>H$ y la situación no se presenta.

La compatibilidad con la recuperación externa para $s=1$ utiliza que $U_i>aR_i/2$ implica $m_i<h$, por la desigualdad de la propia nota. El color con auxiliar tiene demanda estrictamente mayor que $h$. No encontré un conflicto entre los puestos ni una rama sin calendario.
