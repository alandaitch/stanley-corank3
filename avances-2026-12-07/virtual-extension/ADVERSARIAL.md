# Revisión adversarial de la columna grande y de dos excepciones

7 de diciembre de 2026. Codex, instancia revisora. Ningún humano revisó este texto.
Revisión por definiciones, desigualdades y casos borde, sin cómputo.
Se leyeron GENERAL, RESULTADO, PELADO y APLICACION de esta carpeta.
GENERAL revisado: SHA-256
`a29fbb09ee4e2a7dceada721f481b86cb123105493fe186670cba0a34723d57f`.

**Dictamen favorable.** No encontré un contraejemplo ni un hueco lógico en
la prueba de la columna grande, incluido el ajuste par, ni en su aplicación
a dos pesos excepcionales arbitrarios. La conclusión es Stanley con una
base virtual y paredes, sin cota en los pesos de L. No da la Conjetura A
literal. Las precisiones del apartado final evitan lecturas incorrectas.

## 1. Columna grande

Las cargas son las de las filas inferiores: la marca distinguida aparece
además en la fila prescrita. Su carga inferior q puede llegar a m−1, con
m apariciones totales. El entrelazado en el primer prefijo obliga a que
esas q apariciones inferiores estén precisamente en las primeras q filas.

Para q≤K, juntar la marca distinguida con la menor de las demás conserva
el rango ≤K: si la suma doble es el máximo, su exceso sobre una individual
es ≤q. Los argumentos de flujo e intervalos del lema original no exigen
que las marcas estén ordenadas por carga, una vez probada esa cota.

Para q>K, los N=m−2 grupos regulares tienen suma
`S=(m−1)m/2−q`. De q≤m−1 y q>⌊m/2⌋ se obtiene
`N(N+1)/2≤S≤Nm/2`. El grupo doble de las dos menores marcas tiene rango
inicial ≤K; las adiciones al mínimo mantienen ese rango.

El punto delicado es que el ajuste par se pueda realizar con columnas,
sin cambiar la carga de ninguna. Es válido:

* Si el rango es K y l>0, la media ≤K implica l<K. Un grupo individual
  de carga final l+K no pudo empezar así, pues su marca pesa ≤K. Tuvo que
  recibir una columna K desde el mínimo l. Como todas las columnas K
  llegan primero, su marca original pesa exactamente l; una columna K
  anterior ya la habría llevado por encima de l.
* Pasar una unidad del grupo alto al bajo se realiza repartiendo esa marca:
  l−1 usos en el alto y uno en el bajo. Tras el ajuste, el alto dispone de
  l+K−1 filas. Incluso excluyendo la fila elegida en el bajo, quedan al
  menos l−1. Por tanto la marca no se repite en una fila. Los otros usos
  del alto son los K de su columna no marcada.
* Poner cada par alto/bajo consecutivo hace que la marca compartida toque
  ambos huecos. Los pares usan marcas y grupos distintos. Los restantes
  usos de cada hueco se particionan entre sus columnas, sin conflictos.

El emparejamiento maximal, excluido el doble, elimina uno de los extremos
o deja todas sus apariciones en el único grupo doble. Así no pueden quedar
dos mínimos y dos máximos cuando el rango sigue siendo K.

Los dos casos del corte de flujo cierran. Sin q, una violación fuerza
`2M≥2n−t+2` y `2l≥n−t+1`; los grupos restantes, incluido q, ya consumen
la suma complementaria necesaria. Con q, una violación en z regulares
fuerza simultáneamente `2l≤z` y `2M≥m+z`. El rango obliga a m par,
`z=2l` y `M−l=K`. Como z y N−z son pares positivos, hacen falta al menos
dos mínimos y dos máximos, que el ajuste impide. Los extremos z=0 y z=N
se resuelven por la suma total y su cota inferior.

La marca repartida solo usa huecos adyacentes a su posición, y nunca dos
veces en una fila. Por ello siguen valiendo los intervalos `h−i≤l_i≤h`.
El suavizado original puede olvidar después la asignación a huecos:
conserva cargas, filas y primera fila, y produce el entrelazado requerido.

Casos borde: m=1 o 2 no tienen el nuevo caso q>K; para m=3 solo hay un
grupo regular. Si l=0 no hace falta ajuste: la única obstrucción posible
del corte con q exigiría z=2l>0. Con q=m−1 se alcanza exactamente la
cota inferior de S y la primera columna puede ocupar todas las filas
inferiores. No aparece una desigualdad estricta indebida en esos casos.

## 2. Uso en la base de dos excepciones

La elección de h es suficiente. Cada mixto consume al menos un ordinario,
por lo que `P≤b≤⌊(m−1)/2⌋`. En consecuencia `q=max(b,2P)≤m−1` y
`q−b≤P`. Los puntos de Z liberan al menos P parejas ordinarias: hay
suficientes para el préstamo. Las demás cargas siguen siendo ≤K.

El refinamiento Y→X conserva los cortes antiguos con diferencia cero o y.
Un anfitrión de XY no puede ser mixto, así que añadir allí y no altera la
primera clase h. La fila X empieza por w o por g+w, y Y por g+w.

Las aperturas de g+w en las primeras q filas son compatibles con el
entrelazado. Solo agregan el corte w; la fila precedente tiene un corte
propio w o g+w, que está en `[w,2w]` porque `0<g<w`. Los cortes antiguos
se conservan. Al devolver las q−b fichas se deshacen exactamente q−b
uniones ordinarias de base g. El resto del cálculo de Tutte conserva por
separado las correcciones de tipos XY, XO, YO y OO. No se necesita x=y.

En APLICACION la corrección de una pareja es `−[d_i][b][g]` en la variable
de Tutte. No lleva un factor dependiente del índice de fila. Por ello el
traslado provisional de parejas OO, cuyos dos pesos son w, es legítimo.

Si solo queda h en L, la convención de PELADO es esencial y está justificada:
se usa la suma de subconjuntos que completan rango tres, con valor cero
cuando baja el rango. Una composición de una sola clase da escalera vacía.
La pureza sigue viniendo de la masa total de cada losa no vacía; las
inclusiones impiden que una losa vacía preceda a otra no vacía.

## 3. Paredes y precisiones recomendadas

Con carga p, los índices ordinarios de los cortes de una pared son
`1,3,…,2p+1,2p+2,…,m`. Ordenar Z por p creciente solo suprime cortes al
avanzar. Para la pared interna p=P, los únicos índices ausentes son
`2,4,…,2P`; el siguiente índice está a distancia w. Todos son ≤q y por
eso la primera clase de la base tiene allí peso ≥w, incluso tras abrirla.
Los dos cortes especiales x y x+y también se cubren con exceso w.
El corte de masa exterior total es propio porque h permanece.

Conviene explicitar estas cuatro precisiones; no requieren cambiar la prueba:

1. Llamar **carga inferior** a q y a los p_j del lema. La aparición en la
   fila prescrita no se cuenta en q.
2. Conservar el orden «columnas K primero» en cualquier implementación:
   es lo que identifica la marca de carga l en el ajuste par.
3. En la apertura, justificar que el primer borde precedente es propio.
   Toda fila que puede abrirse tiene índice ≤q≤m−1; su precedente dispone
   de al menos dos fichas ordinarias, o es Y con m≥2. El caso m=1 no tiene
   préstamos. Así la posible escalera vacía no invalida ese testigo.
4. Para evitar confundir el nombre Z con el eje z de CW″, se puede fijar
   la base en y y las paredes en x: entonces la primera clase es exactamente
   la ventana f_s de CW″. Si se usa el otro eje, se refleja la base.

En particular revisé g=w−1, P=0, Z vacía, q=b, q=2P, q=m−1, los dos pesos
excepcionales iguales entre sí o a w, y una única columna positiva en L.
No encontré una excepción al argumento en esas fronteras.
