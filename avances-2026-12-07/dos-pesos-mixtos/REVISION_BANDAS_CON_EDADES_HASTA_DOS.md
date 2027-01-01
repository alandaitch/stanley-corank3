# Revisión de Bandas con edades hasta dos en una recta larga

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

## Dictamen

Dos lecturas de [la nota](BANDAS_CON_EDADES_HASTA_DOS.md) y
comprobaciones de los ajustes corregidos del §3. No encontré
brechas. La prueba es a mano, con verificación auxiliar de los
recuentos y las uniones.

## Reducción

De $H=T+J+C+k$ y $2T=F+J$, usando $F=X+s+L_0$ y las fórmulas
para $J,C$, obtuve (1), en particular el coeficiente $5/2$ en
$\delta$. Si el peso exterior es dos o tres, todos los unitarios
se encuentran en la recta de masa máxima y cada incidencia no
descontada en otra recta se carga a una pareja exterior sin
repeticiones. Para peso exterior uno, todos los triples están
en la recta y si no hay triples el corte máximo aporta a $D_+$.
En los casos de peso exterior uno o tres, una recta de masa cuatro
sin triple necesita dos exteriores al menos. Estas observaciones
y $6k+5K<H/4$ justifican las tres alternativas.

## Ajustes

Verifiqué las piezas leyendo las filas de arriba abajo y la
tercera en cada una de las dos mitades posibles de la banda.
En la izquierda lo necesario para no acortar un dos de las barras
es edad positiva en las filas cero y tres. En la derecha se
usa el borde físico del tablero. Arriba siempre basta una edad
máxima de uno. Las diferencias de $(C,J)$ son las del texto y
$2b'+c+2a=(0,1)$. El mayor coste por ajuste unitario es cinco
bandas. La opción de dominós de tres columnas tiene siete unos
frente a los seis del fondo.

Al retirar el extremo superior y sus $3k$ filas, el error en área
física incluye a lo sumo media celda por el reemplazo de $X=-1$.
La cota $D$ lo absorbe junto con los términos lineales de (1).
La banda de dos filas de dominós protege la parte impar de las
bandas de cuadrados. En la primera rama, para $C$ o $J$ la pérdida
por redondear las tres áreas es menor que $18K$. La del fondo
respecto de la referencia es a lo sumo $(D+40K)/3$ en cada
coordenada, y el resto queda sobrado en $2D$. Las dos coordenadas
consumen a lo sumo $20D$ bandas de seis filas. En la segunda rama
se añaden a lo sumo $8K$ barras individuales, que gastan a lo
sumo $24K^2$ celdas. Después se ajustan los unos en bandas de cuatro
filas. En ambas ramas $H/16>200KD$ da las bandas necesarias.

Cuando abundan las marcas, las barras de una columna y los cuadrados
sueltos de dos por dos dejan exactamente $L_0+D_+-\tau$ unos
pendientes. El supuesto de esa rama garantiza su no negatividad.
Comprobé la cabida incluso contando toda el área de los cuadrados
sueltos como coste adicional a la referencia de área.

## Control

Preparé el [programa independiente](revision_bandas_con_edades_hasta_dos/prueba.py)
antes de leer el del autor. El
[registro](revision_bandas_con_edades_hasta_dos/prueba.log) incluye
848 cambios unitarios para anchos de seis a 111, 12 190 sobrantes
y 750 321 pares de celdas en uniones. Además se ensayaron las
cuentas de área y de redondeo sobre 5 000 perfiles sintéticos por
rama. Reproduje después los dos registros, incluidos los 6 253
pares ordenados del programa del autor. Estas verificaciones no
sustituyen las cotas generales.
