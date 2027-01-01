# Revisión de CWR

7 de diciembre de 2026. Codex, instancia revisora. Ningún humano revisó este texto.
Versión leída de `RESULTADO.md`: SHA-256
`ec4223210fd2f1e83b88bac2dea9abe31bdbbcfbaca9f8f74a6847ff9a2f667a`.

**Dictamen.** El empalme, el criterio de dos extremos y el argumento de dos
escalas son correctos para pesos enteros positivos. La correspondencia con
`cadenas_wr.py` es correcta. Para citar la versión virtual abstracta hay que
precisar las cotas de proyección indicadas abajo. Las pilas virtuales de
`virtual-extension/APLICACION.md` tienen la estructura requerida.

## Empalme y ejes

En `gp5_4_ag_lib.escalera`, el corte l de masa M produce
`u<M−l, v<l`. `gamma` asigna u al primer eje transversal y v al segundo.
Por tanto los datos del programa significan:

| Etapa | Tupla del código | Caja transversal |
|---|---|---|
| Prefijo y Z | `(2,(0,1))` | `y<l, x<M−l` |
| X | `(0,(2,1))` | `y<l, z<M−l` |
| Base | `(1,(2,0))` | `x<l, z<M−l` |

Con Z no vacía, CW″ da exactamente la proyección del primer pivote v:
`y<q, x<W−a(v)−q`. Cabe en la caja del prefijo si y solo si
`q≤l≤q+a(v)`. Hay que incluir q=V: es un corte propio porque queda una
clase no vacía de L. Son los `okini` del programa.

Con Z vacía, la base desplazada por X tiene en la franja s la cota
`y<C_s, x<W−C_s−u_s`. La inclusión es precisamente
`C_s≤l≤C_s+u_s`. Si X no es vacía, su proyección es la franja
`x<a(X), y<V`, cuya esquina pide `V≤l≤W−a(X)`. Son las dos pruebas
del bloque `if not Z` de `interno`. Si X es vacía no hace falta esa prueba.
Cuando falta un extremo H2, el cero del código da una ventana menor que la
del extremo real; sigue siendo suficiente.

W1 agrega p_b y deja como proyección su escalera completa. Los demás pasos
del prefijo usan exactamente Lema 4. El rango permanece tres: quedan T no
vacío y dos puntos de L.

## Extremos del prefijo

Sea M la masa de una fila y δ el peso del siguiente pivote. La fila siguiente
tiene masa M−δ. Al poner la mayor clase primera y la segunda última, todo
corte posterior q cumple

`B_s,1−δ ≤ B_(s+1),1 ≤ q ≤ M−δ−B_(s+1),2 ≤ M−B_s,2`.

Así existe un borde anterior a la derecha de q. Antes del primer borde, el
exceso es a lo sumo δ; entre bordes, el salto es a lo sumo δ+1 y el exceso
es a lo sumo δ por integridad. Vale también con dos clases y con empates.
La reflexión simultánea conserva el criterio porque las masas difieren en δ.

La receta original también es válida: todos los saltos salvo el último son
≤δ+1. La última clase posterior de peso ≥`peso(D)−δ` impide que un corte
caiga después del último borde anterior. Si ese exceso es cero o uno, la
positividad de la última clase posterior ya alcanza. Esto coincide con
`exceso_prev`, incluido el orden creciente de la última fila.

## Dos escalas y precisiones de formulación

Por posición general, el resto de la clase que muere antes de p_b es vacío
o un anfitrión de peso ≤H. La clase de v pesa H+t y puede ponerse primera
como receptora en SEP reflejado. Para cada demanda de la unión,
`t≤q≤V≤H+t≤q+H`, de modo que el único corte H+t sirve. Si t>0, ese punto
de T es un rayo individual: otro punto de T en ese rayo daría tres exteriores
colineales. En el corolario, v libre respecto de T hace que los prefijos de
rayos coincidan con todos los C_s de la base.

Precisiones recomendadas antes de citar el texto:

1. **Base virtual.** Pureza, serie y altura solas no controlan las paredes.
   Especificar que cada losa de la base es una escalera de composición de
   masa `m''−C_s`, con extremos f_s y u_s; o exigir directamente las dos
   cotas de proyección usadas en CW″. Con esta interpretación, la extensión
   virtual de la prueba es válida. Las filas de APLICACION cumplen esas masas.
2. Escribir «prefijos no vacíos, incluido el total V», para evitar una demanda
   extra q=0 que el programa no comprueba.
3. Iniciar el corolario con «Bajo las hipótesis de este apartado»: conserva
   posición general, SEP y `H+t≥V`. La frase final con t=0 sigue exigiendo
   `H≥V` y las hipótesis del prefijo.

## Control auxiliar

`control_revision.py` reimplementa el Lema 4 escalar sin importar el buscador.
Controló todas las posiciones de las clases intermedias para los dos mayores
en los extremos, con masa anterior hasta 14: **424.120 pares de filas**.
Para la receta original, con masa hasta 10, controló **73.477 pares**.
También comprobó la reflexión. Resultado: **0 fallas**, 3,805 s de CPU.
El control es escalar; el empalme y la correspondencia de ejes se revisaron
por las cuentas anteriores y por lectura de `gamma`, `CW.etapas` e `interno`.
