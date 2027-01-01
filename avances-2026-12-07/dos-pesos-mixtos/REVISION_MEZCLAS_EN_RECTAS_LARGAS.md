# Revisión de Tres caídas con pesos hasta tres y una recta larga con exteriores mixtos

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

## Dictamen

Dos lecturas de [la nota](MEZCLAS_EN_RECTAS_LARGAS.md), incluida
la aplicación con $k$ grande sin imponer mezcla de pesos. No encontré
brechas. El caso $k>0$ se demuestra a mano. Para $k\le0$ vale
la referencia al resultado asistido por cómputo de dos caídas.

## Cuentas y reserva

Con $t=0$ se tiene $\tau=1$. Al sumar $J-2C+k=m_3$ y
$C-k=m_{\ge4}-1$ se obtiene la fórmula de $\eta$ de (1).
Los demás casos y el tablero A coinciden con RE. Para el hueco
aislado hay necesariamente algún corte de tamaño al menos dos
antes del máximo porque $K\ge6$ y el número de huecos, incluidos los
recuperados, es uno. El ajuste de altura cuando solo hay dos cortes
también deja altura suficiente arriba del rectángulo inferior.

En el §3 la división del ancho produce una razón de área por
casilla de doce filas a lo sumo $12(7+4)=132$. El número de
casillas de la última banda es a lo sumo $K/6$, que cabe en el
margen $K^2$. Al redondear hacia abajo, la posible falta en $F$
es menor que $1+48K$ y la de $\xi$ en valor absoluto no pasa de
$40K+12+108K+5K^2$. Para $k'$ basta descontar el área equivalente
de barras en las casillas y cargar $E/6$ por los treses de arriba.
Las correcciones de cuatro, de $F$ y de tres dejan una diferencia
múltiplo de cuatro en $\xi$. Comprobé que las casillas libres
alcanzan incluso reservando quince para treses sueltos.

## Bandas y rectas

Las bandas completas de cuadrados del §4 necesitan una fila
inmediatamente superior sin ceros cuando se usa la pieza de ancho
siete. La condición sobre $\max(n_2,n_3)$ la proporciona. Las barras
verticales de las bandas parciales quedan protegidas a la derecha
por otras iguales alineadas o por el borde del tablero. El ancho
sobrante se cubre por marcas a la izquierda. Para la banda de
catorce filas, los dominós de las dos filas superiores dan edad uno
justo encima de la pieza central. La protección de los bordes de las
bandas deja inalteradas las edades al apilar el resto. Al imponer
$C,\eta,F,k$ queda fijada toda el área y el recuento de marcas
sueltas en (6) es entero.

Al descontar de $A_0$ todos los posibles puntos no simples quedan
al menos $W/4$ simples. Cada punto simple genera una recta diferente
por cada exterior y sus masas dan (8). La identidad (9) utiliza
$102+21-1=122$ y $36+15-13=38$. Si hay un triple exterior,
los simples de peso al menos dos son a lo sumo $k+\delta$, pues
el máximo ya ocupa una de las rectas de masa al menos cinco. En
el otro caso un doble exterior acota así los simples triples.
Comprobé las cuatro sustituciones en (6) y (9), incluida la última,
donde $Q-V=s+\delta-15q$ deja $8q$ en la cota de $2n_1$.

## Control

El [programa independiente](revision_mezclas_en_rectas_largas/prueba.py)
se preparó antes de consultar el del autor. El
[registro](revision_mezclas_en_rectas_largas/prueba.log) incluye
las tres piezas nuevas y dos de DD, 11 322 bandas parciales y
5 304 uniones para $6\le K\le107$, dieciséis comprobaciones de
márgenes por diferencias finitas en $K=6$ y 236 196 ejemplos
de la identidad (9). Después reproduje ambos registros,
incluidas las 1 036 pilas reducidas del autor. Los controles de
las bandas complementan el argumento general de los bordes.
