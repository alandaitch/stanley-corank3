Revisión hecha por otra instancia de IA (Claude). Ningún humano revisó este texto.

# Revisión de «La ventana apretada no tiene fallas de dos pasos»

*22 de diciembre de 2026. Revisor: otra instancia de IA, Claude Fable 5.2 (Anthropic).*

Nota revisada: [La ventana apretada](VENTANA_APRETADA.md), en la versión anterior a las correcciones. El §7 de la nota dice qué cambió después.

El texto que sigue es el informe del revisor. El autor cambió tres cosas: la lista de archivos del final, el formato de algunas fórmulas y esta cabecera. Los programas y los registros del revisor están en [revision_ventana_apretada](revision_ventana_apretada/).

**Resultado.** No hallé contraejemplos ni errores en los cuatro enunciados. Hay dos hallazgos medios: uno en la prueba del Teorema de los rasgos y otro en una frase del §4.

## 1. Veredicto por enunciado

- **Teorema de los rasgos:** correcto. Su prueba pide una corrección (hallazgo 1).
- **Lema de los rasgos:** correcto. Revisé la prueba línea por línea y no tiene huecos. Pide aclaraciones menores (hallazgos 4 a 6).
- **Teorema de la ventana apretada:** correcto en el cuerpo. El Resumen omite una hipótesis (hallazgo 3).
- **Consecuencia 18:** correcta.
- **Frase «Con la Consecuencia 16» (§4):** no está probada como está escrita (hallazgo 2).

## 2. Hallazgos

### 1. Media. §2, párrafo «Cómputo» y filas $k=2$ de la tabla

- El texto dice: «Con $k=2$ evalúa las disposiciones con F5 cuyas letras $w$ y $z$ son las dos letras extra».
- Conté ese conjunto. No coincide con la tabla.
- La tabla sale con una condición más: $Q$ en el bloque de $e'$, o $Q$ en una sola posición.

| $c$ | según el texto | $Q$ en el bloque de $e'$ | $Q$ posterior a $e'$ | $Q$ anterior a $e'$ | tabla |
|---|---|---|---|---|---|
| 10 | 4200 | 2520 | 420 | 1260 | 2940 |
| 11 | 255 360 | 100 800 | 38 640 | 115 920 | 139 440 |
| 12 | 4 944 240 | 952 560 | 997 920 | 2 993 760 | 1 950 480 |
| 13 | 31 752 000 | 0 | 7 938 000 | 23 814 000 | 7 938 000 |

- No leí el control, así que infiero la condición de las cifras.
- «$Q$ anterior a $e'$» son tres posiciones con la misma cuenta que «$Q$ posterior a $e'$». No distingo cuál evalúa el control.
- La posición que hace falta es «$Q$ posterior a $e'$»: ahí F1 falla.
- Evalué esa clase en las cuatro filas. Todas las disposiciones tienen cadena.
- Con $Q$ anterior a $e'$ vale F1. La prueba no lo dice.
- El teorema no cae: F1 se reduce a $k=0$. Además evalué los conjuntos enteros con $c=10$, 11 y 12.
- **Corrección.** Agregar a la prueba: «Si vale F1, las marcas son las de F1 y $k=0$. Si F1 falla, toda pareja anterior a $m$ es posterior a $e'$».
- Corregir la frase del cómputo: «con $k=2$ evalúa las disposiciones con F5, con $w$ y $z$ extra y con $Q$ posterior a $e'$».
- Confirmar en el control qué posición de $Q$ recorre.

### 2. Media. §4, párrafo «Con la Consecuencia 16»

- La frase habla de toda falla «con (H)».
- (H) es una condición sobre $W_{c-1}$ y $W_c$. No da «$c-3$ suelta en $W_{c-2}$».
- El teorema pide esa hipótesis. El §5 lo admite en «Límites».
- Con palabras abstractas queda un cuarto caso: ventana apretada con $c-3$ emparejada en $W_{c-2}$.
- **Corrección.** Escribir «en un sistema de ternas», o agregar el cuarto caso a la lista.
- Dato: busqué fallas en ese cuarto caso, con toda $W_{c-2}$. No hay ninguna con $c=8$, 9 y 10.
- Son 5640, 396 720 y 17 992 800 disposiciones.
- La frase del §5 sobre la Pregunta W está bien: esa pregunta pide un sistema de ternas.

### 3. Menor. Resumen y título

- La viñeta del Teorema de la ventana apretada omite «$m$ suelta en $W_{c-2}$».
- La «hipótesis fija» aparece recién en el §1.
- **Corrección.** Agregar la hipótesis a la viñeta. Agregar el caso abstracto a «Qué no prueba».

### 4. Menor. §3, cuentas $a_s$, $\alpha_s$, $\ell_s$ y $\ell'_s$

- Se definen «entre las $s$ primeras letras» para todo $s$.
- Si $s$ cae dentro de una pareja, la cuenta pide un orden interno.
- No hay error. Caso I: por (b), una pareja de $C$ entre $e'$ y $Q$ tiene dos altas. Las letras $e$ y $e'$ no son altas.
- Caso II: por (b), esas parejas no tienen bajas. La cuenta $a_s$ se usa solo con $s\le\lambda$.
- **Corrección.** Agregar esas dos frases.

### 5. Menor. §3, punto (2) del Caso I

- El punto usa $B_{s+1}\subseteq Y$. Vale porque el caso (ii) pide $s\le j-2$.
- **Corrección.** Escribir «con $s\le j-2$».

### 6. Menor. §3, notación repetida

- `g` es una letra alta en el Caso II y es $c-1$ en el marco.
- `h_s` convive con la letra $h$. `H` convive con (H).
- `k` es la cantidad de letras extra en el §2 y un lugar en el §3.
- `α_s` y `β` conviven con los casos (α) y (β).
- **Corrección.** Renombrar.

### 7. Menor. §1 y §2, citas de la nota anterior

- «La inversión cambia (α) por (β)» está en la nota anterior solo en una «Lectura», sin prueba.
- «Conserva tiene cadena» no está dicho ahí. Los dos hechos son ciertos.
- Prueba: $[m\,n]$ pasa de los lugares $j$, $j+1$ a $c-1-j$, $c-j$. La pareja de $C$ pasa a $c-2-j$, $c-1-j$. Para la cadena se invierten las tres disposiciones.
- «La ventana sigue apretada»: el §2 anterior prueba (K1), (K2) y el tipo. «Apretada» lo dice su §6.
- **Corrección.** Agregar una línea por cada punto.

### 8. Menor. §1, definición de «ventana apretada»

- Esta nota incluye (K1) y (K2) en la definición. La nota anterior no.
- Después se escribe «apretada con (K1) y (K2)».
- **Corrección.** Unificar.

### Revisión a mano del §3

- **Paso 0.** Cada dato sale de las hipótesis y de que F1 falla. La regla de servir es correcta, también con $s=j-1$.
- **Paso 1 y Paso 2.** Correctos. Los supuestos (a) y (b) son las negaciones exactas.
- **Caso I.** Los puntos (1), (2) y (3) valen. Los tres subcasos cubren todo $k$.
- Bordes del Caso I: $k=1$, $k=I$, $k+1=j-1$ e $I=j-1$ están cubiertos. El punto (1) es una cuenta por lugares y no pide tamaños de prefijo.
- **Caso II.** Los puntos (4), (5) y (6) valen. La cadena de desigualdades de «Primero» cierra, también con $k=1$.
- La inducción con $h_s$ y $q_s$ es correcta. Una letra $\beta$ media no baja la suma.
- **§2.** Las operaciones conservan cada rasgo, también con una letra marcada en una pareja partida y con $\omega$ en $Q$.
- Las cotas $k\le 1$, $k\le 2$ y $c-3\le 8+k$ son correctas.
- **§4.** El uso de la inversión y la Consecuencia 18 son correctos.

### Observaciones (no son errores)

- El Lema no usa $W_c$ ni (K1). De (K2) usa solo las dos parejas de $W_{c-1}$.
- Por eso «continuación ⟺ rasgo» no depende de $W_c$.
- Los subcasos con $Q'$ no son vacíos. Con $c=10$ aparecen 72 y 1092 veces por lado.
- Ejemplo del Caso I, con $c=10$: $W_8=\{1,2\},\{5,6\}$, $W_9=\{3,4\},\{7,8\}$, $C=0\;3\;[5\,6]\;[1\,2]\;7\;4$, $B=5\;6\;[3\,4]\;[7\,8]\;0\;1\;2$.
- Los subcasos que la prueba cierra por contradicción no aparecieron nunca.
- La nota cambió durante la revisión. La fila $k=1$, $c=11$ pasó de «ver el registro» a 1 651 644. Mi cifra, calculada antes, es la misma.

## 3. Qué corrí

Usé unos 40 minutos de procesador, con a lo sumo 6 procesos a la vez. Ninguna corrida dio error.

**Validación de mi programa.**

- Reproduce las fallas publicadas en ternas: 16, 144 y 1152 con $c=7$, 8 y 9. Son las mismas líneas del archivo.
- Reproduce 24 y 216 fallas abstractas con (H), con $c=7$ y 8.
- Una fuerza bruta en Python, sin poda, da las mismas cifras con $c=8$.
- La búsqueda con y sin memoria de estados muertos da las mismas salidas en seis corridas chicas.

**c. Tabla del §2.** Reproduje todas las filas.

| $k$ | $c$ | ventanas | evaluadas | sin rasgo | resultado |
|---|---|---|---|---|---|
| 0 | 8 | 36 | 720 | 66 | coincide |
| 0 | 9 | 190 | 22 800 | 2550 | coincide |
| 0 | 10 | 294 | 246 960 | 31 320 | coincide |
| 0 | 11 | 140 | 940 800 | 130 032 | coincide |
| 1 | 9 | 216 | 25 920 | 1853 | coincide |
| 1 | 10 | 1330 | 1 117 200 | 100 650 | coincide |
| 1 | 11 | 2352 | 15 805 440 | 1 651 644 | coincide |
| 1 | 12 | 1260 | 76 204 800 | 8 829 912 | coincide |
| 2 | 10 a 13 | 756, 5320, 10 584, 6300 | ver hallazgo 1 | no aplica | ventanas coinciden |

- Con $k\le 1$: toda disposición con rasgo tiene cadena. Toda disposición sin rasgo carece de continuación.
- Cifras por rasgo, para comparar con el registro. $k=0$, $c=8$: F1=600, F2=43, F3=18, F4=100, F5=10.
- $k=1$, $c=12$: F1=38 102 400, F2=22 367 232, F3=16 719 264, F4=20 696 472, F5=7 838 544.

**a. Teorema, en toda ventana apretada y toda $W_{c-2}$ con $m$ suelta.**

| $c$ | ventanas | disposiciones | fuera del tramo, con cadena | entre $p$ y $h$ | continuación = cadena = rasgo |
|---|---|---|---|---|---|
| 8 | 104 | 9120 | 6336 | 2784 | 1692 |
| 9 | 2204 | 626 400 | 432 216 | 194 184 | 136 498 |
| 10 | 27 608 | 27 888 840 | 19 149 480 | 8 739 360 | 6 789 756 |

**b. Lema directo.**

- Continuaciones: 16 528 ($c=8$), 5 735 982 ($c=9$) y 1 472 265 736 ($c=10$).
- En cada una decidí el caso por los lugares y comprobé el rasgo de ese lado.
- Donde F1 falla, comprobé cada paso de la prueba: $\Delta$, (a), (b), los puntos (1) a (6) y el subcaso.

**d. Muestreo con más letras y más parejas.**

- $c=11$: 600 000 disposiciones, con 1 a 4 parejas abajo.
- $c=12$: 80 000. $c=13$: 3600.
- La mitad de las muestras fuerza parejas entre $e'$ y $Q$.
- Son 2,5·10⁹ continuaciones. Ninguna viola el Lema ni la equivalencia con cadena.
- «Continuación ⟺ rasgo», completo con $c=11$: 19 910 880 disposiciones.
- Lo mismo con $c=12$, en 10 de los 30 pares $(p,h)$: 123 832 800 disposiciones.

**e. Consecuencia 18, directa y sin usar (K1) ni (K2).**

- $c=7$, 8 y 9: toda ventana de ternas con dos parejas en $W_c$. Ninguna falla tiene $\{c-3,c-2\}$ en $W_{c-1}$.
- $c=10$: toda ventana de ternas con $\{7,8\}$ en $W_9$. Son 85 638 pares $(W_9, W_{10})$ y 20 892 480 disposiciones. Ninguna falla.

**Otros datos de la nota.**

- Fallas publicadas: 11 056. Ninguna está en una ventana apretada. Coincide.
- §5, tipo T no apretado: 200, 5361 y 74 720 ventanas. Coincide.
- Ahí no hay fallas con $c=9$ ni con $c=10$.

## 4. Qué no revisé

- El control del autor y sus registros, por la regla.
- La nota anterior. Tomé como hipótesis el Método, la parte (T), el Lema de rigidez, el Corolario G2 y el Teorema de la anfitriona.
- La obtención de (K1) y (K2) en la Consecuencia 18.
- $k=2$, $c=13$, con $Q$ anterior a $e'$: 23 814 000 disposiciones. Solo las conté. Tienen F1.
- El teorema con cadena en toda ventana de $c=11$. Ahí hay casos finales, muestras y «continuación ⟺ rasgo».
- Los otros 20 pares $(p,h)$ de $c=12$.
- La Consecuencia 18 con $c\ge 11$.
- Las fallas del dato del §5 con $c=11$.
- Las fallas publicadas de $c=10$: leí el archivo, no las rehice.
- Los tiempos del §6, las corridas con `s` y las partes del control en Python.

## Archivos

Están en [revision_ventana_apretada](revision_ventana_apretada/).

- `rev.cpp`: el núcleo en C++, con la definición literal.
- `ingenuo.py`: la fuerza bruta en Python.
- `fallas_publicadas.py`: lee las fallas publicadas.
- `out/`: los registros de las corridas.
- Los demás archivos de texto son listas de fallas para la validación.
