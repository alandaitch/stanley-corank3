# Lectura fría del paquete del Teorema 4

12 de diciembre de 2026. Claude Fable 5.2. Ningún humano revisó este texto.

Leí PAQUETE.md, verifica.py y prueba_verificador.py como lector externo.
Comparé con INDUCCION.md, MEZCLA.md (§1, §3, §5, §6) y TRES_MAS_UNO.md (§1 a §3).
Ignoré la línea reservada de la §6.
Llamo **grave** a un hueco que debilita lo que el paquete afirma.
Llamo **menor** a un error de copia o a una omisión sin efecto.

## 1. Dictamen

- No hallé errores matemáticos en los Lemas 3, 6 y 8.
- La región de la §4 coincide con INDUCCION, §1.
- Las reglas de verifica.py coinciden con la §3 del paquete.
- Hay cuatro hallazgos graves: L1, L2, L3 y L4.
- L1 a L3 son huecos del verificador o del texto de la §5.
- L4 es un error en la tabla de revisiones.
- Los datos reales no caen en esos huecos, según mis controles de la §7.

## 2. Tarea 1: el enunciado

**L5 (menor). "Cumple Stanley" está mal dicho.**
El paquete dice: el vector $h$ de la matroide ponderada.
TRES_MAS_UNO dice: el vector $h$ del dual de la expansión ponderada.
El paquete no define la expansión ponderada.
Tampoco dice que la matroide es simple.
Tampoco dice que $w$ y $a$ son enteros positivos.
Arreglo: copiá el enunciado de TRES_MAS_UNO en el marco.
Agregá una frase: la expansión reemplaza cada punto por copias paralelas.

**L6 (menor). Hipótesis que sobran o faltan.**

- (H4) no es una hipótesis. Es una nota de alcance. Pasala a las notas.
- El Lema 1 del paquete habla de "toda configuración del marco".
  El marco del paquete no pide $H_3 \ge 1$ ni $C \ge 1$.
  Así el Lema 1 es falso como está escrito: la cota (a) pide $C \ge 1$.
  INDUCCION sí pide las dos cosas. Arreglo: agregá "con (H2)".
- La §4 no dice cuándo $h_3^{\max}$ no está definido. INDUCCION lo dice. Copiá esa frase.
- El paquete no nombra el rango de $Q$ ni el de $T$.
  INDUCCION cita el Lema 2 de MEZCLA: $\operatorname{rk}(Q) = 3$, y $\operatorname{rk}(T) = 3$ si $m \ge 3$.
  Controlé esa prueba: cierra con (H2).
- El caso $m = 2$ no aparece en la §5. Allí $G_T^0$ es vacío y D′ no se usa.
  Arreglo: una frase en el cierre.
- El eje partido no pide hipótesis nuevas. Usa $Q$ pavimento para $\sigma = 0$.
  El paquete no lo dice. Ver L7.

El resto coincide con la fuente: $2 \le m \le 12$, los tipos de recta y las rectas libres.

## 3. Tarea 2: lemas, región y §5

**Lo que coincide.**

- La región: las cotas (a) a (f) son las de INDUCCION, §1.
- El Lema 3: enunciado y prueba son copia fiel. Rehíce cada cota. Todas cierran.
- El Lema 6: copia fiel. La prueba cierra.
- El Lema 8: copia fiel. Rehíce $o(n) = o(n - 3) + 1$. Cierra.
- La §3: reglas y conteo coinciden con MEZCLA, §1.
- Los tamaños de $E$ por $m$ coinciden: 1, 2, 12 y 8.

**L3 (grave). El paso de la §5 no cierra como está escrito.**
El paso dice: $v' \notin E \cup P$, pues $n - k > 2m$.
Eso usa un hecho que el paquete omite.
INDUCCION lo dice: cada vector de $E \cup P$ cumple $n \le 2m$ o está en $X$.
Controlé el hecho a mano con la lista `EXCLUIDOS`. Vale.
Los ocho vectores de $m = 12$ tienen $n = 25 > 24$. Están en $X$.
El verificador no controla ese hecho. Ver L1.
Arreglo: copiá la frase de INDUCCION antes de la base.
Agregá también $v \in R_m(n)$ en el paso.

**L7 (menor). El cierre de la §5 salta pasos.**
INDUCCION arma $S$ y $K$ y prueba cuatro cosas.

- $S \subseteq \{0, \dots, n - 3\}$, por la altura del $2w$ de abajo.
- $S \cap K = \emptyset$.
- $|S| \le H_3 \le L_3$, por la cota 2 de TRES_MAS_UNO.
- El Lema 5 de MEZCLA da entonces $G_Q^0$.

El paquete resume todo en una frase. Un lector no puede rehacerlo.
Para $P$, INDUCCION controla los datos del Lema de Dos Caras.
Son $q_1 = 4 \le \lfloor n/3 \rfloor$ y $q_2 = 3 \le \lfloor n/3 \rfloor - 1$.
También $q_1 + q_2 = 7 \le H_3 \le L_3$, y $\sigma = 0$ por $Q$ pavimento.
El paquete no da ninguno de esos datos.
Arreglo: copiá esos dos párrafos de INDUCCION, §4.

**L8 (menor). La §3 esconde dónde entra $Q$ pavimento.**

- (R5) de MEZCLA pide que $G_Q^0$ omita la unidad $(j, n - 3 - j, 0)$. El paquete lo omite.
- (R3′) de MEZCLA pide que $G_Q^0$ contenga la unidad de la columna $j$.
  El paquete dice "es pura sin más".
- El paquete nunca define "unidad".

Arreglo: copiá las dos condiciones y la definición de unidad.

**L9 (menor). El Lema 2 del paquete no da los vectores nuevos.**
El paso los usa: $(n + 3, m, H_3 + m, C, H, V)$ y los otros dos.
Arreglo: copiá la lista de INDUCCION, §2.

## 4. Tarea 3: la cadena de la §2

Todas las notas y revisiones citadas existen. Los enlaces relativos resuelven.

**L4 (grave). La frase sobre "otra familia de modelos" está al revés.**

- TRES_MAS_UNO.md dice en su encabezado: Antigravity.
- Su revisión dice: Antigravity, modelo Pro.
- Así el paso 2 tiene autor y revisor de la misma familia.
- El informe de D′ dice: Codex. Sus revisiones son de instancias de Claude.
- Así el paso 1 es el único con revisor de otra familia que el autor.

La §2 dice que solo el paso 2 tuvo revisor de otra familia.
La §8 dice que D′ no tiene revisión de otra familia.
Las dos frases confunden "otra que Claude" con "otra que el autor".
Arreglo: agregá una columna "autor" a la tabla.
Decí para cada paso si autor y revisor son de la misma familia.
Corregí la última viñeta de la §8.

**L10 (menor). Las revisiones leyeron versiones viejas.**

| nota | líneas hoy | líneas revisadas |
|---|---|---|
| MEZCLA.md | 283 | 273 |
| BANDAS.md | 174 | 155 |
| INDUCCION.md | 354 | menos; la §16 leyó un parche aparte |

SEGMENTOS.md cambió el 9 de diciembre. Su revisión es del 8.
Arreglo: decí en la §2 qué versión leyó cada revisión.

**L11 (menor). Dos frases de la §2 no tienen respaldo.**

- "Rondas 1 a 7": la ronda 7 revisa CONO.md. INDUCCION tiene seis rondas y la §16.
- "Desde la ronda 3, la misma instancia": REVISION_INDUCCION.md no lo dice.
  Su encabezado dice solo "instancia revisora independiente".

Arreglo: escribí "rondas 1 a 6 y §16". Citá la fuente de la segunda frase o borrala.

Los demás datos coinciden: fechas, modelos y secciones citadas.
SEGMENTOS, §1, tiene las reglas. BANDAS, §1, tiene las unidades.

## 5. Tarea 4: el verificador

**Lo que controla bien.**

- La huella: SHA-256 del contenido sin comprimir.
- Las alturas como formas: pide $A \ge 0$ y $A + B \ge 0$. Es correcto para $w \ge a$.
- (R1) a (R5) y (R3′): coinciden con la §3.
- La pureza: la exige si la altura no es la forma nula. Es el lado seguro.
- El conteo de celdas.
- La tabla de $h_3^{\max}$: una programación dinámica exacta sobre $m$ puntos.
- La cobertura: testigos distintos más excluidos igual al tamaño de la región.
  Los dos grupos están en la región y son disjuntos. Así la partición es exacta.
- La hipótesis del Lema 6 en cada vector con esa etiqueta.

Así los cuatro puntos de la §6 son ciertos. Pero no alcanzan para la base de la §5.

**L1 (grave). El verificador no ata el eje partido a $P$.**
Una línea con `eje:` vale como testigo de cualquier vector.
El verificador no cuenta esas líneas ni mira su $n$.
La §5 pide cuadrícula relajada fuera de $E \cup P$.
El paso antepone bloques solo a cuadrículas relajadas.
Un eje partido con $n \ge 2m + 1$ rompería el paso sin que nada falle.
Arreglo: juntá los vectores con `eje:`. Pedí que sean exactamente $v_A$ y $v_B$.
Agregá el punto a la lista de la §6.

**L2 (grave). Los cinco vectores del Lema 7 no tienen control.**
El verificador controla la hipótesis del Lema 6. No controla la del Lema 7.
El paquete dice que las pruebas de los Lemas 5 y 7 son a mano.
El Lema 7 sí es a mano. Su uso en los cinco vectores no lo es.
INDUCCION da a mano solo el ejemplo $(10, 11, 8, 21, 0, 0)$.
Los otros cuatro dependen de `no_realizables.py`, fuera del paquete.
Arreglo: agregá la cota (g) al verificador. Son unas quince líneas.
Pedí que cada vector con etiqueta "Lema 7" la viole.
Otra salida: escribí la cuenta a mano de los cuatro vectores.

**L3, parte del verificador.**
El verificador no controla que cada excluido cumpla $n \le 2m$ o esté en $X$.
Las etiquetas están escritas a mano.
Arreglo: una línea. Pedí $n \le 2m$ o etiqueta "Lema 6" en cada excluido.

**L12 (menor). La prueba de daños no prueba las reglas.**
prueba_verificador.py daña copias de los testigos.
Toda copia dañada cambia la huella. Así el verificador falla siempre por la huella.
La prueba no muestra que fallen las reglas ni la cobertura.
Arreglo: agregá una opción que omita la huella. Usala en esa prueba.
Pedí además que el mensaje de falla sea el esperado.

**L13 (menor). Detalles.**

- La comparación de reglas usa `induccion.controla`, no solo `mezcla.verifica_grilla`. La §6 dice otra cosa.
- La rama del eje partido tiene solo ocho casos en esa comparación.
- Las líneas de z3 ya están en los testigos. Con $m = 9$ salen 7 repetidos.
  La §6 no lo dice. El lector puede creer que son piezas aparte.
- Una línea sin filas levanta una excepción. No queda como falla ordenada.
- El archivo de z3 no tiene huella.

## 6. Tarea 5: lo que le falta a un lector humano

**L14 (menor en la prueba, grave para el uso). El paquete no se sostiene solo.**
Un lector sin el repositorio no puede seguir estos puntos.

1. Qué es la expansión ponderada, su dual y por qué el corrango es tres.
2. Qué es el ideal 3D: la cuadrícula, la pieza de $Q$ y la pieza de $T$.
3. Por qué una recta $(r, s)$ cuesta un bloque de rebajas. Es el Lema 1 de TRES_MAS_UNO.
4. Por qué basta el conteo: la identidad (1) de TRES_MAS_UNO.
5. Qué son $G_Q^0$, $G_T^0$ y una unidad.
6. El enunciado del Lema 5 de MEZCLA, con $S$, $K$ y $L_3$.
7. El enunciado del Lema de Dos Caras y la definición de $\Gamma(m_1, m_2)$.
8. Qué afirma D′, con una frase.
9. Las pruebas de los Lemas 1 y 2. Son cortas y el teorema las usa.
10. La lista de $E$ en el texto. Hoy está solo en el código.
11. El formato de una línea de testigo. Hoy está solo en verifica.py.
12. Un ejemplo chico de cuadrícula con su vector. Sirve el de MEZCLA, §5.

**L15 (menor). El lector no puede correr el verificador.**

- Los testigos no están en el repositorio. El paquete no dice dónde bajarlos.
- Rehacerlos pide z3 y unas nueve horas en total.
- El paquete no da las versiones. INDUCCION sí: Python 3.12.7 y z3-solver 5.4.1.0.
- Con otra versión de z3 la huella puede cambiar. INDUCCION lo avisa. El paquete no.

Arreglo: publicá los testigos o al menos los de $m \le 8$.
Copiá las versiones y el aviso sobre la huella.

## 7. Lo que corrí

Fueron cómputos livianos. No son parte del paquete.

- Corrí verifica.py con $m = 2, 3, 4, 5$ y $9$. Pasó. Con $m = 9$ tardó 73 segundos.
- Busqué `eje:` en los testigos de $m = 11$. Hay dos líneas: $v_A$ y $v_B$.
  No busqué en los otros $m$.
- Escribí una programación dinámica propia para la cota (g).
  Los cinco vectores del Lema 7 la violan. $v_5$ la cumple, como dice INDUCCION.
- No corrí prueba_verificador.py. No controlé sus cifras de la §6.
- No corrí $m = 10$, 11 ni 12.

## 8. Lo que no revisé

- La prueba del Lema 5 de INDUCCION, que es larga.
- Las pruebas de D′, del Lema de Dos Caras y del Lema 5 de MEZCLA.
- `bloques.py` y la búsqueda con z3.
- El contenido de las revisiones citadas. Miré solo sus encabezados y versiones.
