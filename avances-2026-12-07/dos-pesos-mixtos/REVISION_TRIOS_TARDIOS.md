# Revisión de dos centros con dos niveles llenos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta

Revisé [Tríos tardíos](TRIOS_TARDIOS.md) sin consultar su programa ni su registro.
Comprobé el argumento a mano.

Usé la partición de secundarias del §1.
Cuando $A<K$, una recta máxima evita ambos centros.
En $\mathcal D$ se repone el rayo elegido de $p$ si mide al menos dos.
Esto conserva la partición y evita descontar dos veces el común.

La suma de masas de los pisos cuenta las parejas fuera de $L_0$.
Cada secundaria de tamaño $j$ aporta una parte de cada tamaño desde uno hasta $j-1$.
Después de reservar los extremos faltan exactamente $r$ tríos, $\beta_1$ parejas y $E-\xi$ unidades.
La caída $u_s-u_{s+1}$ vale cero o uno, incluso al final.
La corrección sustituye una igualdad por un descenso a la salida.
A la entrada hace el cambio inverso.
Si continúa después del salto, el primer origen posterior corregido es $u_\tau$.
El residuo uno y $B_{\tau+1}\ge u_\tau-1$ dejan espacio para ese origen.
El ancho corregido permanece no negativo durante los descensos siguientes.

La ventana se comprueba mediante dos enteros vecinos como posibles cortes.
Para perder ambos deben quedar estrictamente dentro del mismo trío.
El corte amenazado no coincide con el final siguiente por (3).
Si queda dentro de la franja siguiente, tampoco coincide con una separación de tríos.
El desplazamiento del origen solo puede llevarlo al otro residuo interior módulo tres.
Queda el resto terminal de dos unidades.
Una pareja allí elimina el corte amenazado.
Se necesitan a lo sumo $r$ parejas obligatorias y $\beta_1>r$.
Las capacidades descuentan dos unidades por piso para tríos y una para parejas.
El presupuesto (4) cubre también el corrimiento y $\xi$.

Para (6) resté a los pares de secundarias el máximo admitido para $P$.
Quedan al menos $k(k+K)/2$ pares en $\mathcal D$.
Al aplicar la mayoración binomial del §4 se obtiene (6).
En (7) basta la convexidad en $j$ y redondear hacia abajo.
Bajo $E\le k+O$ verifiqué $k\le26$ y $6\le M\le8$.
Para $M=8$ resulta $E\le48<50$.
Para $M=7$ se obtiene $k\ge24$ y falla (6).
Para $M=6$, las tres sustituciones sucesivas dan $k\le21,20,19$.
La última sustituye $K=6$ y $O\le9$.
Quedan $O\le8$ y $18\le k\le19$.
El refinamiento cuenta los pares de $P$ con coste adicional $3k/2$.
Da $12E\ge315$ o $12E\ge351$, frente a $312$ o $324$.
La otra cota de (4) usa dos cuadráticas estrictamente positivas.
Las esquinas deficientes de ambas paredes conservan sus extremos altos.
El tramo bajo de $q$ usa como máximo tres.
La arista queda cubierta cuando $d>0$.

## 2. Control independiente

Escribí el [programa](revision_trios_tardios/control.py) y obtuve el [registro](revision_trios_tardios/control.log) antes de leer el control original.
Usé Python 3.12 con aserciones.
Muestreé 4500 restricciones de cada plano proyectivo de órdenes $5,7,11$.
Fijé dos centros en el infinito y probé ambas orientaciones admisibles.
Conservé casos con $D_2\ge k>D_3$ y alguna restante de tamaño al menos cinco.
Conté las orientaciones y las repeticiones.

Construí conjuntos de cortes y quité simultáneamente los dos interiores de cada trío.
Busqué directamente los cortes sin testigo y resolví esos casos primero.
Completé las parejas desde la derecha de cada piso.
Verifiqué ventanas, capacidades, inclusiones de proyecciones y cobertura de todas las esquinas deficientes.
En una submuestra formé las piezas dilatadas con $w=1,2$ según la iteración.
Usé pesos $3,5$ en los centros.
Generé el ideal desde sus sitios superiores y comprobé la cobertura de las demás cajas.
Contrasté su serie con el numerador por rectas y puntos de la geometría completa.

| Orden | Casos | Corrimientos | Con pareja obligatoria | Ideales contrastados |
|---:|---:|---:|---:|---:|
| 5 | 3309 | 77 | 2515 | 223 |
| 7 | 4019 | 374 | 3382 | 250 |
| 11 | 3336 | 310 | 2994 | 250 |

**Ejemplo con ambos ajustes.**
Use el plano de orden cinco.
Numere el infinito vertical por $0$ y la pendiente $m$ por $m+1$.
Numere el punto afín $(x,y)$ por $6+5x+y$ en residuos mínimos no negativos.
Tome $p=0$, $q=1$ y
$$
 Q=\{2,5,6,7,9,11,13,16,17,19,20,21,23,24,25,26,27,28,29,30\}.
$$
Resultan $K=M=6$, $A=5$, $d=2$, $k=14$ y $E=30$.
Los tres pedidos iniciales son $49,25,8$.
Las listas son $P=(2,2,3,4,4)$ y $S=(5,3,3,4,3)$.
En $Y$ hay una pareja, cuatro ternas, diez cuaternas, tres quíntuplas y dos séxtuplas.
El primer salto va de $B_1=15$ a $B_2=13$.
Como $u_1=u_2=3$, se corrige solo el primer origen.
El piso once contiene un trío desde tres hasta seis.
En el doce se obliga la pareja desde tres hasta cinco.

## 3. Segunda vuelta

Leí la versión completa y el programa original después de terminar el control independiente.
Reproduje ambos registros sin diferencias.
El §6 distingue los perfiles numéricos de las geometrías realizadas.
Ambos controles son datos y no intervienen en la prueba.

Sin objeciones pendientes.
