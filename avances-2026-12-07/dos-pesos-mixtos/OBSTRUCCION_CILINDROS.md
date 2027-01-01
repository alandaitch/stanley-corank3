# Obstrucción cuadrática al transporte por cilindros

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Candidato a mano. No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance

Tomá $m=4a$ puntos unitarios colineales, con $a\ge5$.
Agregá dos puntos genéricos $h,p$ de pesos uno y $f$, respectivamente.
Conservá la recta de $m$ puntos y usá pares para las demás rectas.
La simplificación de rango tres es conexa.
En efecto, una descomposición exigiría una componente de rango uno.
Borrar cualquier punto conserva el rango.

Construimos un certificado por cilindros válido exactamente para $f\ge3a-1$.
Al bajar a $f=1$, cualquier certificado de este modelo cambia al menos $m^2/8$ etiquetas.
Se permite cambiar las proyecciones y todas las marcas.
La cuenta admite cualquier permutación de ejes.
Otro certificado sirve para todo $f\ge1$.
La obstrucción afecta al transporte de un certificado elegido.

## 2. Modelo y criterio exacto

Usá exponentes desde cero.
Llamá $D=m-1$ y $R_j=\sum_{i=0}^{j-2}(i+1)t^i$.
Esta última serie corresponde al dual de $j$ puntos simples de rango dos.
Contrayendo un representante de $p$, los $m+1$ puntos restantes quedan en clases distintas.
Al borrar $p$ completo queda la recta con un coloop.
Distinguiendo los conjuntos generadores según toquen $p$, la serie buscada es
$$
 H_f=[f]R_{m+1}+t^fR_m,\qquad [f]=1+t+\cdots+t^{f-1}.
$$

Para cada dirección $i=x,y,z$ elegí un ideal de orden $E_i$ en los otros ejes.
Permití ideales vacíos.
Pedí grados a lo sumo $D$ y suma de áreas $\binom{m+1}{2}$.
El cilindro $C_i$ deja libre el eje $i$ sobre $E_i$.
Para dos direcciones $i,j$, fijá el exponente $s$ del tercer eje.
Sean $A_i(s),A_j(s)$ los anchos respectivos sobre $j,i$.
Exigí
$$
 A_i(s)+A_j(s)\le m-s,\qquad 0\le s\le D. \tag{1}
$$
En grado $D$ son intervalos opuestos sobre una fila de $m-s$ posiciones.
Por (1) no se superponen.
Por la suma de áreas cubren todo el grado $D$ entre los tres cilindros.
Etiquetá cada monomio de ese grado con su única dirección.
Tomá esta etiqueta en los cilindros infinitos, antes del recorte.
La unión cubre los grados menores por divisibilidad.
En grados mayores las intersecciones siguen vacías.
Por eso la serie de la unión es $R_{m+1}/(1-t)$.

Marcá celdas en cada $E_i$, incluyendo sus esquinas maximales.
Para $u\in E_i$ poné $d_i(u)=\min_{v\ge u}(|v|-|u|)$ entre marcas dominantes.
Pedí el siguiente histograma total.
$$
 F(0)=2m-1,\qquad F(j)=m-1-j\quad(1\le j\le m-2).
 \tag{2}
$$
Las otras frecuencias son cero.
En la columna de $u$ conservá las primeras
$$
 \ell_i(u)=f+D-|u|-d_i(u)
$$
celdas.
Cada marca genera una caja de grado maximal $f+D-1$.
Su unión es pura.

**Criterio.** La serie coincide con $H_f$ exactamente cuando ninguna cola retirada toca otro cilindro infinito.
En efecto, la resta formal de todas las colas da
$$
 \frac{R_{m+1}-t^f\sum_j F(j)t^{D-j}}{1-t}=H_f,
$$
pues (2) da $\sum_jF(j)t^{D-j}=R_{m+1}-(1-t)R_m$.
Una celda de $k>0$ cilindros queda cubierta por $b$ después del recorte.
La unión real supera la resta formal en $\mathbf1_{b>0}-1+k-b$ para esa celda.
Es positivo exactamente si $k\ge2$ y $b<k$.
Nunca es negativo.
Por tanto no hay cancelaciones entre excesos.

## 3. Dos certificados

**Certificado para los pesos grandes.** Tomá $E_z$ vacío.
Para exponente $s$ de $z$, usá los anchos
$$
 A_x(s)=\min(a+1,m-s),\qquad A_y(s)=(m-a-1-s)_+.
$$
La suma da $m-s$.
Para las parejas con $z$ basta la cota de grado en cada proyección.
Las áreas son
$$
 |E_y|=\binom{3a}{2},\qquad
 |E_x|=\binom{4a+1}{2}-\binom{3a}{2}=\frac{7a^2+7a}{2}.
$$

Marcá todas las esquinas de ambos ideales.
En $E_x$ marcá además la columna $y=0$.
Todas las esquinas de $E_x$ tienen grado $D$.
Las de $E_y$ tienen grado $D-a-1$.
Trasladá $E_y$ en $a+1$ posiciones horizontales solo para contar edades.
Los diagramas forman el triángulo de grado hasta $D$.
La columna inicial tiene edad cero.
Toda otra celda de grado trasladado $q$ tiene edad $D-q$.
Así se obtiene (2).

En $E_y$ todos los largos valen $f+a+1$.
Alcanzan a cubrir el ancho de $E_x$.
En $E_x$ la columna marcada tiene largos $f+D-s$, suficientes frente a $E_y$.
Las demás columnas de $E_x$ tienen largo $f$.
El mayor ancho contrario es $3a-1$ y se alcanza en $s=0$.
Allí hay celdas de $E_x$ fuera de la columna marcada.
El criterio da exactamente $f\ge3a-1$.
Si $f<3a-1$, el exceso ocurre precisamente para
$$
 1\le y\le a,\qquad z\ge0,\qquad x\ge f,\qquad x+z\le3a-2.
$$
Allí se retira la cola de dirección $x$ dentro del cilindro de dirección $y$.
El exceso total vale $a\binom{3a-f}{2}$.

**Certificado para todos los pesos.** Tomá solo $E_z$ no vacío.
Usá el triángulo de grado hasta $D$.
Marcá todas las celdas de grado $D$ y toda la columna $x=0$.
El conteo anterior da (2) y no hay intersecciones.
En particular sirve con $f=1$.

## 4. Área forzada al bajar el peso

Tomá cualquier certificado de los §§1 y 2 con $f=1$.
Por (2) existe una celda transversal $u\in E_i$ de edad $m-2$.
Su largo es $2-|u|$.
Considerá todos los monomios de grado $D$ que cumplen ambas condiciones.

- Los exponentes transversales dominan $u$.
- El exponente del eje $i$ alcanza al menos $2-|u|$.

Todos deben llevar la etiqueta $i$.
En efecto, si alguno pertenece a otro cilindro, disminuí sus exponentes transversales hasta $u$.
El punto resultante sigue en ese otro cilindro por divisibilidad.
Pero está en la cola retirada de $u$, contradicción con el criterio.

Los umbrales suman dos.
El número de monomios forzados es $\binom{D-2+2}{2}=\binom{m-1}{2}$.
En el certificado de pesos grandes ningún eje recibía más de $\binom{3a}{2}$ etiquetas.
Aquí usamos $a\ge5$.
Luego deben cambiar de etiqueta al menos
$$
 \binom{4a-1}{2}-\binom{3a}{2}
 =\frac{7a^2-9a+2}{2}\ \ge\ \frac{m^2}{8}
$$
monomios de grado $D$.
Esto vale aunque se redefinan todos los ideales y se permuten los tres ejes. $\square$

## 5. Control

El [programa](control_obstruccion_cilindros.py) arma ambos certificados para $5\le a\le12$.
Comprueba áreas, proyecciones, etiquetas, edades, cierre y pureza.
Compara los histogramas de grado con el numerador de rectas.
Usa $f=1,3a-2,3a-1,3a,2m$.
En 80 ideales recorre 1.721.938 monomios.
Los 16 excesos corresponden al primer certificado bajo su umbral.
El [registro](obstruccion_cilindros.log) documenta el control.
Ejecutá `python3 -B control_obstruccion_cilindros.py`.
El control numérico no interviene en la demostración.
