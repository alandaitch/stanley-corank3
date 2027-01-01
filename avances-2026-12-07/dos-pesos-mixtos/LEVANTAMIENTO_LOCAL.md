# Levantamiento local de una capa en una pila tropical

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Dos preguntas finitas

Usamos los [pasos de pilas tropicales](../../avances-2026-11-29/general/RESULTADO.md), §3.1.
Escribimos $\Delta_d$ para los exponentes de grado $d$ en tres variables.
Sea $T\subseteq\Delta_d$ el conjunto de caras previas.
Una firma $\sigma$ da a cada $t\in T$ un eje $i$ como color.
La cara se mueve a $t+e_i$.
Usamos el cono
$$
           C_i(t)=\{u\in\Delta_d:u_j\le t_j\text{ para todo }j\ne i\}.
$$
La firma es monótona si $T\cap C_i(t)$ tiene color $i$ cuando $t$ lo tiene.
Se permite dar además una lista inicial de colores posibles para cada $t$.
Por ejemplo, esto permite imponer colores guardados de una pila tipada para este paso.

Llame $V\subseteq\Delta_{d+1}$ al conjunto siguiente de caras.
Debe contener todas las imágenes.
Además, cada cara agregada, ajena a las imágenes, debe respetar la regla de la recta.
Esto significa que no pertenece a $e_i+C_i(t)$ para ningún $t$ de color $i$.
Llamamos compatible al paso si admite tal firma monótona.
La compatibilidad usa la definición por caras.
No impone una partición monótona de todo el espacio.

**Resultados candidatos a mano.**

- Dados $T,V$, se decide la compatibilidad mediante tres comparaciones locales por cara anterior.
- Dados $T$ y $s$, prescriba la capa siguiente $B'$ de grado $d$.
  Se decide si existe $V$ compatible de tamaño $s$ con esa capa.
  Si $k=|B'\setminus T|$, bastan $64^k$ pruebas de listas de colores.
  Para $k\le s-|T|$ bastan $8^k$.
  Se obtiene un testigo en caso afirmativo.

Cada prueba toma tiempo polinómico en las capas dadas y el tamaño de sus coordenadas.
Los dos resultados se aplican a certificados comprobando separadamente las series.
El segundo extiende [Inserción sin crecimiento](OBSTRUCCION_E_TRES.md) a capas que pueden crecer.

## 2. Cómo decidir una firma simultánea

Para cada punto $t\in T$ sea $D(t)$ su lista de colores permitidos.
Antes de pintar, conserve $i$ en $t$ exactamente si
$$
                i\in D(u)\quad\text{para todo }u\in C_i(t)\cap T.       \tag{1}
$$
Llame admisibles a los colores conservados.
La condición es necesaria por monotonía.
Se hereda del centro a todos los puntos de $T$ en su cono.
En efecto, para $u\in C_i(t)$ se cumple $C_i(u)\subseteq C_i(t)$.

**Lema.**
Basta que cada punto tenga algún color admisible.
Aquí los conos pueden tener huecos fuera de $T$.

**Prueba.**
Si dos conos de colores distintos se cortan, uno contiene al centro del otro.
En efecto, $C_i(t)\cap C_j(u)\ne\varnothing$ implica $t_i\le u_i$ y $u_j\le t_j$.
La comparación en la tercera coordenada da $t\in C_j(u)$ o $u\in C_i(t)$.

Pinte de $z$ todos los puntos de $T$ sin $x$ ni $y$ admisibles.
Pinte también de $z$ los puntos de $T$ en sus conos de color $z$.
Llame $Z$ al conjunto pintado.
Para $t\notin Z$, un cono de color admisible $i\in\{x,y\}$ no toca $Z$.
En efecto, de tocarlo contendría algún centro que no admitía $i$.
Esto contradice la herencia.

En $T\setminus Z$ tome todos los puntos $t$ sin color $y$ admisible.
Pinte de $x$ a cada $u\in T\setminus Z$ que para alguno de esos $t$ cumpla
$$
                          u_x\ge t_x,\qquad u_y\le t_y.
$$
Estos $u$ admiten $x$.
Si $u_z\le t_z$, se usa $u\in C_x(t)$.
Si $u_z>t_z$, se tiene $t\in C_y(u)$.
En ese caso $u$ tampoco admite $y$ y debe admitir $x$.

Pinte el resto de $y$.
La región de $x$ es cerrada hacia $x$ por transitividad de las dos desigualdades.
Su complemento relativo es cerrado hacia $y$ por la misma razón.
Los conos usados no tocan $Z$ y este ya era cerrado hacia $z$.
La firma es monótona y respeta todas las listas. $\square$

## 3. Cuando se conocen ambas capas superiores

Filtre primero las listas iniciales por (1).
Para cada $t$ conserve de esas listas solo los colores $i$ que cumplan
$$
             V\cap(e_i+C_i(t))=e_i+(T\cap C_i(t)).                      \tag{2}
$$
Entonces hay compatibilidad exactamente cuando queda algún color en cada punto.

**Necesidad.**
Suponga que $t$ tiene color $i$.
La monotonía obliga a mover todo $T\cap C_i(t)$ por $i$.
Recíprocamente, tome $v$ del lado izquierdo.
No puede ser una cara agregada, por la regla de la recta.
Si es imagen por un eje $j\ne i$, su predecesor $v-e_j$ pertenece a $T\cap C_i(t)$.
La monotonía impondría a ese predecesor el color $i$, contradicción.
Por tanto es una imagen por $i$ de un punto del cono indicado.

**Suficiencia.**
La igualdad (2) se hereda al restringir un cono al mismo color.
Aplique el §2 con las listas filtradas.
Si se dieron listas iniciales arbitrarias, aplique también (1) a esas listas.
La firma obtenida tiene todas sus imágenes en $V$.
Si un $v\in V$ viola la regla de agregados, (2) lo reconoce como imagen.
En efecto, su predecesor indicado tiene el color correcto por monotonía.
Eso da la compatibilidad.

Las imágenes son distintas para toda firma monótona.
Una colisión $t+e_i=u+e_j$ con $i\ne j$ implicaría $u\in C_i(t)$.
Esto también servirá en el algoritmo siguiente.

## 4. Cuando se prescribe una capa inferior

Pida ahora que los divisores de grado $d$ de $V$ sean exactamente $B'$.
Es necesario que $T\subseteq B'$ y $s\ge |T|$.
Suponga ambas condiciones y ponga
$$
        L=B'\setminus T,\qquad k=|L|,\qquad r=s-|T|.
$$
Para $v\in\Delta_{d+1}$ escriba $\partial v=\{v-e_i:v_i>0\}$.
Use los siguientes conjuntos de candidatos.
$$
 U=\{v:\partial v\subseteq B'\},\quad
 W=\{v\in U:\partial v\cap L\ne\varnothing\},\quad U_0=U\setminus W .
$$
Basta ensayar los tres sucesores de cada punto de $B'$ para formar $U$.
Se tiene $|W|\le3k$.
Cada elemento de $W$ tiene como máximo dos predecesores en $T$.

Un candidato $v\in U_0$ no usado como imagen se puede agregar libremente.
Si violara la regla para $t$ de color $i$, entonces $v-e_i\in T\cap C_i(t)$.
Por monotonía sería una imagen.

### Algoritmo general

Enumere para cada $w\in W$ una de las siguientes opciones.

- Omitirlo.
- Usarlo como agregado.
- Usarlo como imagen, indicando su predecesor en $T$.

Hay a lo sumo cuatro opciones por candidato, de donde resulta la cota $64^k$.
Rechace si los candidatos usados no cubren $L$ mediante sus predecesores.
Denote por $a$ el número de agregados indicados y por $b$ el de imágenes indicadas.
Exija
$$
        a\le r,\qquad b\le |T|,\qquad
        0\le |T|-b\le |U_0|,\qquad r-a\le |U_0|-(|T|-b).              \tag{3}
$$

Prepare las listas de colores con estas reglas.

1. Prohíba todo color cuya imagen quede fuera de $U$ o en un candidato omitido.
2. Para cada imagen indicada fije el color de su predecesor indicado.
   Si hay exigencias incompatibles, rechace.
3. Para cada agregado indicado $w$, prohíba $i$ en todo $t$ con $w\in e_i+C_i(t)$.

Las reglas se acumulan por intersección.
La tercera también impide usar un agregado como imagen.
Aplique el §2.
Si se obtiene una firma, sus imágenes en $W$ son exactamente las indicadas.
Las otras $|T|-b$ están en $U_0$ y son distintas.
Complete con los agregados indicados y con $r-a$ candidatos libres restantes de $U_0$.
Esto es posible por (3).
Se cubre $T$ mediante las imágenes y $L$ mediante los candidatos usados.
Así se obtiene el $V$ requerido.
Recíprocamente, toda solución induce una elección enumerada y satisface las pruebas.

### Algoritmo cuando $k\le r$

Enumere solo el subconjunto $W'\subseteq W$ de candidatos disponibles.
Exija
$$
             L\subseteq\bigcup_{w\in W'}\partial w,\qquad
             |U_0|+|W'|\ge s.
$$
Prohíba colores con imagen fuera de $U_0\cup W'$.
Para cada $w\in W'$ y cada $i$ con $w-e_i\in L$, imponga
$$
                 i\notin D(t)\qquad\text{si }w-e_i\in C_i(t).          \tag{4}
$$
Use solo predecesores con $w_i>0$.
La condición (4) es necesaria si se usa $w$, incluso como imagen por otro eje.
Por el §3 toda posición usada dentro de ese cono debe provenir de $T$.

Obtenga una firma por el §2.
Todo candidato disponible no usado como imagen puede agregarse.
Una infracción de la regla exigiría un predecesor en $L$ por monotonía.
Pero eso lo excluye (4).
Para cubrir los puntos de $L$ pendientes elija a lo sumo un agregado por punto.
Se consumen a lo sumo $k\le r$ agregados.
Complete libremente hasta el tamaño $s$ por la cota de capacidad.
Esto demuestra suficiencia.
En una solución dada, tomar $W'=W\cap V$ demuestra necesidad.
El número de subconjuntos probados no supera $8^k$.

## 5. Aplicación a certificados

Si $V$ se da de antemano, hay que verificar su serie y la de $T$.
Si se prescribe $B'$, se verifica la serie de sus divisores hasta grado $d$.
Se toma $s$ igual al coeficiente pedido en grado $d+1$.
Entonces los criterios anteriores deciden exactamente el paso.
Para un paralelo se exige $r=0$ y no hay agregados.

Cuando $B'$ es desconocido y se conocen las cuentas deseadas, se puede enumerar $L$.
Tiene tamaño $k=h'_d-h_d$.
Basta tomar los subconjuntos de $\Delta_d\setminus T$ de ese tamaño.
Para $k=1$ son tantos como las ausencias antiguas y hay hasta cuatro opciones por candidato.
Enumerar $L$ queda fuera de las cotas $64^k$ y $8^k$ para una capa fijada.

## 6. Control independiente de los algoritmos por enumeración de firmas

El [programa](control_levantamiento_local.py) produce el [registro](levantamiento_local.log).
Se usó Python 3.12 con aserciones.
Este control del autor no participa en las pruebas.

Para $0\le d\le2$ recorrí todos los subconjuntos de los grados $d$ y $d+1$.
Admití incluso los vacíos, sin exigir perfiles de matroides.
Probé dos regímenes de listas iniciales.
En el libre se permiten los tres colores.
En el restringido se suprime el color de índice $(t_x+2t_y)\bmod 3$.
Los índices de $x,y,z$ son cero, uno y dos.

Enumeré directamente las firmas, comprobé su monotonía y probé todos los subconjuntos de agregados permitidos.
Comparé el resultado con el §3 para cada par $T,V$.
Contrasté luego los dos algoritmos del §4 para cada $T\subseteq B'$ con $k\le2$.
En vez de fijar $s$, cada opción válida aporta el intervalo de tamaños alcanzables.
En el algoritmo general el intervalo entero es de $|T|+a$ a $|U_0|+a+b$.
En el algoritmo para $k\le r$ va de $|B'|$ a $|U_0|+|W'|$.
La comparación usa la unión de esos intervalos para cada par de capas.
Las dos últimas columnas cuentan ternas $(T,B',s)$ aceptadas, cada una en su rango.

| Grado | Listas | Pares de caras | Compatibles | Pares de capas | General | Con $k\le r$ |
|---:|---|---:|---:|---:|---:|---:|
| 0 | Libres | 16 | 15 | 3 | 7 | 7 |
| 0 | Restringidas | 16 | 14 | 3 | 7 | 7 |
| 1 | Libres | 512 | 348 | 26 | 74 | 59 |
| 1 | Restringidas | 512 | 288 | 26 | 71 | 59 |
| 2 | Libres | 65536 | 20496 | 496 | 1147 | 709 |
| 2 | Restringidas | 65536 | 8752 | 496 | 549 | 307 |

No hubo discrepancias.
