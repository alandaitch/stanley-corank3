# Revisión independiente de Cadena de dos rectas

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta a mano

Revisé [Certificados para las dos rectas pesadas](CADENA_DE_DOS_RECTAS.md).
Uso su notación $d=q-1$ y $m=qd$.
La prueba depende de [Base de dos rectas](BASE_DE_DOS_RECTAS.md), con revisión separada.

Las listas de masas reflejan todas las rectas por cada centro eliminado.
Desde $S_j$ hay $q$ rectas transversales.
Cada una tiene $d$ exteriores y la posición correspondiente sobre $r$.
La recta $s$ solo aporta una parte si queda algún otro punto suyo.
Al pasar a los $R_i$ ya no queda ningún $S_j$.
Las transversales aportan entonces únicamente sus $d$ exteriores.
Las posiciones suprimidas se contabilizan con peso cero.

Dentro de cada lista de centros solo cambia la parte final.
Los cortes internos de la lista siguiente estaban ya en la anterior.
El único paso entre ambas familias requiere el peso $a_1$ del siguiente centro.
Cada corte siguiente es múltiplo de $d$.
La condición (1) da una suma parcial dentro de la ventana.
Esta suma no puede igualar el total previo porque el corte siguiente es propio.
Con todos los $b_j$ nulos no hay paso entre familias.

Verifiqué las tres condiciones suficientes de (1).
Basta tomar la primera suma parcial que alcance el múltiplo pedido.
Si el primer término ya lo alcanza, el exceso no supera $a_1$.
El primer supuesto controla directamente los incrementos posteriores.
En el segundo supuesto la primera suma ya alcanza $qd$.
En el tercero, la suma anterior dista al menos $d$ por divisibilidad.
El incremento está acotado por $d+a_1$, como se requiere.

Si $c\ge d-1$, cada corte interior del cruce alcanza un múltiplo de $d$.
La distancia hasta ese múltiplo es a lo sumo $d-1$.
La parte final positiva garantiza que sirve incluso el múltiplo $m$.
La inclusión final utiliza la proyección prescrita de la base.
Cuando $c=0$ se permutan las coordenadas para usar la proyección adecuada.

## 2. Comprobación independiente

Preparé el [programa](revision_cadena_de_dos_rectas/control.py) antes de leer el código de la nota.
El [registro](revision_cadena_de_dos_rectas/control.log) usa Python 3.12 y NumPy.
Los controles no intervienen en la prueba.

Construí los máximos en coordenadas positivas partiendo de los cortes de la base.
En cada inserción revisé la proyección de todos los máximos previos contra la nueva escalera.
Al terminar calculé la altura de cada columna sobre el plano $xy$.
Cada columna de altura $h$ aporta $t^{x+y}(1-t^h)$ tras multiplicar la serie por $1-t$.
Aquí $x,y$ son los exponentes ordinarios.
Otras dos diferencias dan el numerador.
Lo contrasté con las incidencias de las rectas, descartando las de menos de dos puntos.

| Orden | Masa | Máximos | Monomios |
|---|---:|---:|---:|
| 5 | 182 | 125 | 593860 |
| 5 | 84 | 100 | 56040 |
| 7 | 394 | 343 | 6206858 |
| 7 | 158 | 294 | 416066 |

Por cada orden probé esos dos casos y dieciséis adicionales.
Los adicionales incluyen las tres condiciones suficientes y la ausencia de centros sobre $s$.
Para cada uno usé $c=0,1,d-2,d-1$.
Comprobé ambas variantes donde estaban permitidas, con 28 construcciones por orden.
Los resultados coincidieron en todas.

## 3. Segunda vuelta

Releí la nota con la incorporación del §4 para todo $c$.
La permutación de la base proporciona las dos proyecciones requeridas simultáneamente.
En la parte nueva con $x<c$ basta el rectángulo de lados $c,m$.
Cuando $c=0$ esa parte está vacía.
En la parte trasladada aumentan en $c$ únicamente las longitudes horizontales necesarias.
Cada corte previo $jd$ ofrece exactamente ese aumento en la última lista (3).
Así se obtiene la proyección requerida para reponer los demás centros por $z$.

Revisé también el generador de la nota y sus comprobaciones.
Reproduje ambos registros sin diferencias.
No quedan observaciones pendientes.
