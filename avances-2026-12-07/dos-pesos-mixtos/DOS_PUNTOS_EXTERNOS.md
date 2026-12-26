# Reducción binaria con dos puntos externos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance

Sea $N$ de rango tres sin lazos.
En la simplificación hay una recta con $r$ puntos y solo dos puntos fuera de ella.
La recta de esos dos puntos no contiene ningún otro punto de la simplificación.
Los dos externos tienen peso uno.
Los puntos de la primera recta tienen pesos enteros positivos $g_1>\cdots>g_r$.
Escriba $G=\sum_i g_i$.

Considere el anillo de Stanley–Reisner de los independientes del dual $N^*$.
Tome cualquier sistema de parámetros lineales sobre un cuerpo y cualquier elección de coordenadas en el espacio de dimensión tres que queda en grado uno.
Un ideal inicial monomial se llama puro aquí cuando el conjunto inferior de sus monomios estándar es puro, es decir, todos sus maximales por divisibilidad tienen el mismo grado.

**Consecuencias candidatas a mano de [Formas binarias](FORMAS_BINARIAS.md).**
Ninguna de esas reducciones tiene inicial monomial puro en los casos siguientes.

- $r\ge4$, $g_1<2g_r$, con cualquier orden monomial ordinario.
- $r\ge5$, $g_1+g_2<3g_r$, con cualquier valuación de los coeficientes y pesos de las variables en el marco de esa referencia, cuando el inicial es monomial.
  También se permiten los desempates monomiales.

La segunda desigualdad implica $g_1<2g_r$.
Los ejemplos $7,6,5,4$ y $12,11,10,9,8$ satisfacen respectivamente las dos hipótesis.
El resultado obstruye una vía particular hacia Stanley.
No excluye ideales monomiales de la serie correcta obtenidos por otros medios.

La reducción que probamos abajo es independiente de la obstrucción binaria.
Solo usa $g_1<2g_r$ y el tamaño de $G$ para deducir que un inicial puro en tres variables produciría uno puro en dos variables.

## 2. Todas las reducciones lineales

Escriba $Y,Z$ para las formas lineales que representan los puntos externos en el anillo polinómico $R$ de tres variables tras imponer los parámetros.
Por cada punto de la recta hay $g_i$ formas lineales, una por elemento de su clase.
Sea $f_i$ su producto.
No se exige que las formas de una misma clase sean proporcionales.
Ponga
$$
                       F=\prod_i f_i,\qquad F_i=F/f_i.
$$

Toda terna de elementos que sea base de $N$ da tres formas lineales independientes.
En efecto, los subespacios coordenados correspondientes a las bases del dual forman la variedad del anillo de independientes.
Esto también se ve sobre la clausura algebraica, pues un vector anula el ideal de no caras exactamente cuando su soporte está contenido en una cara.
Imponer parámetros lineales deja un espacio lineal de dimensión tres antes de exigir las no caras.
La intersección con cada subespacio coordenado debe reducirse a cero.
Las tres coordenadas complementarias restringidas a ese espacio son por tanto independientes.
El mismo argumento da el recíproco para cualquier sustitución lineal de rango tres con esta propiedad.

Los generadores del ideal de no caras provienen de los complementos de los hiperplanos de $N$.
En efecto, un conjunto es independiente en el dual si y solo si su complemento contiene una base de $N$.
Los hiperplanos se obtienen de las rectas de la simplificación tomando todas las copias.
Así el ideal de la reducción es
$$
                J=(YZ,F,YF_1,\ldots,YF_r,ZF_1,\ldots,ZF_r).
$$

Módulo $Y$ denote las imágenes por barras y escriba
$$
                  I_Y=(\bar F_1,\ldots,\bar F_r)\subset R/(Y).
$$
Las $\bar f_i$ son binarias coprimas por parejas, y cada una es coprima con $\bar Z$.
Lo primero usa las bases con $Y$ y un elemento de cada una de dos clases distintas de la recta.
Lo segundo usa las bases con $Y,Z$ y un elemento de la recta.
Valen las mismas afirmaciones al intercambiar $Y,Z$.
Las hipótesis no exigen que el sistema de formas realice todas las dependencias de $N$.

## 3. Tres series de Hilbert

Use $H$ para la serie del cociente binario por $I_Y$ o por $I_Z$.
Es la misma en los dos casos y vale
$$
        H(t)=\frac{1-\sum_i t^{G-g_i}+(r-1)t^G}{(1-t)^2}.             \tag{1}
$$
En efecto, al reducir una relación $\sum_i h_i\bar F_i=0$ módulo $\bar f_j$, se obtiene que $h_j$ es múltiplo de $\bar f_j$.
Los cocientes suman cero y dan un módulo libre de relaciones con $r-1$ generadores de grado $G$.
De (1) se obtiene que $H$ termina en grado $G-2$ con coeficiente $r-1$.

Módulo $Y$ el ideal queda $(\bar F,\bar Z I_Y)$.
Su cociente tiene serie
$$
                        [G]+tH,\qquad [G]=1+t+\cdots+t^{G-1}.         \tag{2}
$$
En efecto, el ideal cociente por $\bar Z$ es $I_Y$ por coprimalidad con $\bar F$, y al imponer además $\bar Z$ queda la serie $[G]$.

En tres variables
$$
                        J:Y=(Z,F_1,\ldots,F_r).
$$
La inclusión de derecha a izquierda es inmediata.
Para la otra, si $Yh\in J$, reduzca módulo $Z$.
La cuenta del párrafo anterior, intercambiando los dos externos, da que la imagen de $h$ pertenece a $I_Z$.
Esto prueba la igualdad.
La sucesión de multiplicación por $Y$ y (2) dan
$$
                           H_{R/J}=[G]+2tH.                            \tag{3}
$$
La última dimensión positiva es $2r-1$ en grado $G-1$.

**Certificado positivo.**
Sea $A$ la escalera binaria de anchos $g_1,\ldots,g_r$.
Sus esquinas tienen exponentes $(s-1,G-s-1)$ para cada suma $s$ de un prefijo propio no vacío.
Tiene serie (1), sumando las franjas entre cortes.
Un certificado explícito de Stanley para este matroide es
$$
         \{1,z,\ldots,z^{G-1}\}\ \cup\ xA(x,z)\ \cup\ yA(y,z).
$$
Las tres partes son disjuntas y dan (3).
Los divisores que salen de las dos últimas partes al quitar el factor $x$ o $y$ están en el eje $z$.
Cada parte tiene todos sus máximos en grado $G-1$.
Así la construcción es pura aunque las iniciales estudiadas no lo sean.

## 4. Paso a dos variables

**Proposición candidata a mano.**
Suponga $r\ge4$, $g_1<2g_r$ y $G>2r-1$, con $G-g_1>1$.
Si $J$ tiene inicial monomial puro, hay una elección de coordenadas binarias en $R/(Y)$ para la cual $I_Y$ tiene inicial monomial puro con la misma regla restringida.
Estas hipótesis auxiliares se cumplen bajo las del §1.

Usamos multiplicatividad de iniciales y conservación de dimensiones por grado.
Con un orden ordinario se toma el término mayor.
Con una valuación, los términos de peso mínimo se reducen al cuerpo residual.
Para un inicial monomial, todo monomio del inicial en un grado se obtiene como inicial de alguna forma del ideal en ese grado, salvo un factor escalar.
En efecto, por la eliminación del [§2 de Formas binarias](FORMAS_BINARIAS.md) las columnas pivote de una base reducida son exactamente las coordenadas del espacio inicial monomial.
Cada fila de la base, nula en las demás columnas pivote, tiene por inicial solo el término de su propio pivote.

El único generador de grado dos de $J$ es $YZ$.
Como su inicial es monomial, los de $Y,Z$ lo son.
Nombre $x$ a la variable inicial de $Y$ y $y,z$ a las otras dos.
Elimine $x$ mediante $Y$.
Cada término con $x$ empeora estrictamente por esta sustitución.
Así, para $J_0=\operatorname{in}J$,
$$
        J_0\cap \kappa[y,z]\ \subseteq\ \operatorname{in}(J\bmod Y),      \tag{4}
$$
con $\kappa$ el cuerpo residual o el original según corresponda.
En efecto, un inicial monomial sin $x$ se conserva en la imagen de su representante.
Usaremos también que si un inicial es monomial, los divisores de cada uno de sus monomios estándar siguen siendo estándar.

### Iniciales lineales distintas

Suponga $\operatorname{in}Z=y$, omitiendo escalares.
En los grados menores que $G$, el lado derecho de (4) es $y\operatorname{in}I_Y$, pues $\bar Z$ conserva inicial $y$.
Se puede aplicar (4) intercambiando $x,Y$ con $y,Z$.

Los monomios estándar de $J_0$ son la unión de dos caras, una sin $x$ y otra sin $y$, porque $xy\in J_0$.
Por (2) y (4) cada cara tiene al menos la serie $[G]+tH$ coeficiente por coeficiente.
Su intersección, contenida en el eje $z$, tiene serie a lo sumo $[G]$ por (3).
Al contar la unión resulta igualdad en las tres cotas.
En particular (4) es igualdad de espacios en cada grado.
Por tanto $\operatorname{in}I_Y$ es monomial, ya que hasta grado $G-2$ al multiplicar por $y$ se obtiene un espacio monomial y en los grados siguientes es pleno.

La parte estándar sin $x$ y divisible por $y$ es $y$ veces los estándares de $\operatorname{in}I_Y$.
Un monomio de esa parte no puede prolongarse en $x$.
Por pureza, todos sus máximos tienen grado $G-1$.
Al dividir por $y$ se obtiene la conclusión.

### Iniciales lineales iguales

Suponga $\operatorname{in}Z=x$.
La forma $\bar Z$ en $y,z$ es no nula.
Su inicial debe ser un monomio.
Si tuviera ambos términos, en grado $G-1$ el lado derecho de (4) estaría contenido en el ideal de una forma lineal binomial.
Tal ideal no contiene monomios.
Habría entonces $G$ estándares de grado $G-1$ sin $x$, contra (3) y $G>2r-1$.
Elija los nombres de modo que $\operatorname{in}\bar Z=y$.

Defina conjuntos inferiores en las variables $y,z$ por
$$
      A=\{u:xu\notin J_0\},\qquad B=\{u:yu\notin J_0\},
$$
donde $u$ recorre monomios.
El ideal $J_0$ contiene $x^2$.
Por (4), la cara sin $x$ carece de potencias de $z$ en el ideal hasta grado $G-1$.
Por encima de ese grado todo está en el ideal.
Así los estándares son la unión disjunta del eje de longitud $G$, $xA$ e $yB$.
Por (3),
$$
                          H_A+H_B=2H.                               \tag{5}
$$

En los grados hasta $G-2$ valen las inclusiones de espacios
$$
       \langle u:u\notin B\rangle
        \ \subseteq\ \operatorname{in} I_Y
        \ \subseteq\ \langle u:u\notin A\rangle .                     \tag{6}
$$
La primera sale de (4) porque $\operatorname{in}(J\bmod Y)$ es $y\operatorname{in}I_Y$ hasta grado $G-1$.
Para la segunda, cada $h\in I_Y$, escrito como polinomio en $y,z$, cumple $Zh\in J$.
En efecto, se expresa $h$ por los $\bar F_i$ y al levantarlos la diferencia es múltiplo de $Y$.
Basta ahora usar $\operatorname{in}Z=x$ y la multiplicatividad.
Las inclusiones implican $A\subseteq B$.

Como $x^2\in J_0$, la pureza obliga a que $A$ sea puro de grado $G-2$.
También $B$ es puro del mismo grado.
Si $u$ es maximal en $B$, el monomio $yu$ no se prolonga en $y,z$.
Tampoco se prolonga en $x$, pues se necesitaría $yu\in A\subseteq B$.
Concluye por pureza en tres variables.

Los dos conjuntos tienen escaleras con esquinas en grado $G-2$.
En cada uno sume uno a la primera coordenada de cada esquina y ordene esos enteros como cortes entre cero y $G$.
Las diferencias entre cortes consecutivos, incluyendo los extremos, dan una composición de $G$.
Para una composición de partes $a_j$ la serie tiene numerador
$$
             1-\sum_j t^{G-a_j}+(\#\{j\}-1)t^G
$$
con denominador $(1-t)^2$.
Se obtiene sumando por franjas de la escalera.
Por (1) y (5), las dos listas de partes juntas contienen dos copias de cada $g_i$ y ninguna otra parte.

Toda esquina de $A$ también es esquina de $B$, por inclusión e igualdad de grados.
Por tanto las partes de $A$ se obtienen agrupando partes consecutivas de $B$.
Como $2g_r>g_1$, ninguna agrupación puede tener dos o más partes.
Se deduce $A=B$.
Ahora (6) es igualdad, y en grados más altos el ideal binario ya es pleno.
Resulta que $\operatorname{in}I_Y$ es monomial y tiene por estándares el conjunto puro $A$.
Esto termina la proposición y da las consecuencias del §1 aplicando [Formas binarias](FORMAS_BINARIAS.md).

## 5. Control

El [programa](control_dos_puntos_externos.py) generó el [registro](dos_puntos_externos.log).
Ejecute con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_dos_puntos_externos.py
~~~

Se hicieron cuatro cálculos exactos sobre los racionales.

- Con pesos $7,6,5,4$ se usó el orden lexicográfico $x>y>z$ y $m=1$.
- Con pesos $12,11,10,9,8$ se usó $10000$ veces la valuación $3$-ádica y pesos de variables $(0,1,101)$, con $m=3$.

En cada par se tomó $Y=x$ y se probó $Z=y$ o $Z=x+my$.
Las formas de la recta fueron
$$
              z+(10k+1)y+(2k+(k\bmod2))x.
$$
En el primer par $k$ numera los elementos desde uno, de modo que incluso las copias de una clase llevan formas distintas.
En el segundo numera las clases desde uno.
Se comprobaron pendientes distintas entre clases en ambas proyecciones.

Se trabajó en grados hasta $G-1$.
En el caso valuativo los pesos separan monomios distintos de cada grado en ese rango, incluso contando la contribución de los coeficientes.
Se redujo primero por $YZ$ y después se hizo eliminación exacta sobre los monomios restantes.
En efecto, módulo $YZ$ los múltiplos de $YF_i$ se pueden calcular restringiendo $F_i$ y sus multiplicadores al plano $Z=0$.
Se procede simétricamente con $ZF_i$.
En cada grado se compararon las dimensiones de las dos familias con (1) y (3), y sus inclusiones con la proyección binaria.
El registro indica la cantidad de maximales estándar por debajo del grado final y un ejemplo de cada caso.
Cuando las iniciales coinciden también da $|B\setminus A|$.

Por separado se probaron las 347736 agrupaciones consecutivas, incluida la identidad, de las permutaciones de $r,r+1,\ldots,2r-1$ para $3\le r\le7$.
Solo la identidad mantuvo el máximo por debajo de $2r$.
Estos datos no intervienen en la prueba.
