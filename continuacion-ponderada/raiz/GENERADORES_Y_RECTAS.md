# Cuándo hacen falta más generadores monomiales que rectas

Un ideal de orden $I$ es un conjunto finito no vacío de monomios, cerrado por divisibilidad.
Su complemento es un ideal monomial $J$ en tres variables.
Sea $\mu$ la cantidad de generadores minimales de $J$.
Sea $T$ la cantidad de monomios maximales de $I$.

**Lema.** Siempre vale $T\le 2\mu-5$, incluso sin suponer pureza.

La desigualdad ya figura en el teorema 6.3 de Bayer, Peeva y Sturmfels.
Damos una demostración directa para esta aplicación. [Monomial Resolutions, 1998](https://doi.org/10.4310/MRL.1998.v5.n1.a3)

**Prueba.** Cortemos por niveles de la tercera coordenada $z$.
A cada altura, los generadores ya activos prohíben cuadrantes en el plano $xy$.
En $z=0$ hay $m_0\ge2$ generadores, incluyendo potencias puras de $x,y$.
Son minimales también al proyectar, porque todos tienen altura cero.
Las esquinas prohibidas minimales tienen coordenadas $(a_i,b_i)$ con $a_i$ creciente y $b_i$ decreciente.
Contienen sendas intersecciones con los ejes.
Las esquinas permitidas maximales son precisamente $(a_{i+1}-1,b_i-1)$ entre esquinas prohibidas consecutivas.
Esto sigue recorriendo cada intervalo entre sus abscisas.

Incorporemos después los demás generadores por altura creciente, en cualquier orden entre empates.
Ningún cuadrante previamente activo cubre la esquina de uno que recién entra.
Eso contradiría su minimalidad tridimensional.
Un nuevo generador $(a,b)$ en el plano elimina cierta cantidad $k$ de esquinas prohibidas minimales.
Quedan entonces una esquina más y $k$ menos.
Las esquinas permitidas maximales que destruye corresponden a índices consecutivos.
En efecto, se requieren exactamente $a_{i+1}>a$ y $b_i>b$.
Dos índices consecutivos que cumplen ambas condiciones rodean una esquina prohibida eliminada.
Distintos pares consecutivos rodean esquinas distintas.
Por tanto destruye a lo sumo $k+1$ esquinas permitidas maximales.

El último generador es una potencia pura de $z$.
Cualquier otro tiene altura estrictamente inferior, por su minimalidad.
Su cuadrante empieza en $(0,0)$ y destruye las $k$ esquinas prohibidas anteriores.
En ese paso existen exactamente $k-1$ esquinas permitidas maximales.

Cada maximal $(x,y,z)$ de $I$ desaparece al pasar a altura $z+1$.
Hasta su desaparición, $(x,y)$ sigue siendo maximal permitido en el plano.
Así se cuenta a lo sumo una vez por su generador destructor.
Más precisamente, cada maximal original proporciona una esquina destruida distinta en aquel paso.
El conteo puede incluir otras esquinas creadas transitoriamente entre generadores de igual altura.

El barrido empieza con $m_0$ esquinas prohibidas y termina con una.
Hubo $\mu-m_0$ inserciones, cada una sumando uno menos su $k$.
Por tanto $\sum k=\mu-1$.
En la última inserción ahorramos dos respecto de $k+1$.
Concluimos
$$ T\le(\mu-1)+(\mu-m_0)-2\le 2\mu-5.\qquad\square $$

**Consecuencia geométrica.** Sean $m,b$ los números de puntos y rectas de una simplificación de rango tres.
Los pesos de sus puntos pueden ser arbitrarios.
El número de maximales exigido por Stanley es
$$ T=1-m+\sum_L(|L|-1). $$
Este es el último coeficiente del vector dual.
Sale directamente del [numerador por incidencias](../geometry/SEMILINEAL.md).
Si $T>2b-5$, todo testigo puro requiere más de $b$ generadores en su ideal complementario.
Por tanto falla cualquier construcción que pretenda generar ese ideal mediante una sola relación monomial por recta.

En un plano proyectivo de orden $q$ hay $b=m=q^2+q+1$ rectas y puntos.
Cada recta tiene $q+1$ puntos, por tanto $T=1+(q-1)b$.
Para $q\ge3$ resulta $T>2b-5$.
En orden tres hay trece rectas. La cota exige al menos dieciséis generadores complementarios.
Esto vale también para pesos comunes, donde ya existe un ideal puro.
La obstrucción concierne al número de relaciones y alcanza cualquier multiplicidad.

**Interpretación algebraica.** Los circuitos del dual son los complementos de las rectas completas.
Por lo tanto el ideal de Stanley–Reisner de su complejo de independencia tiene $b$ generadores.
Al cocientar por parámetros lineales, sus imágenes siguen generando el ideal resultante.
Todo monomio de grado máximo es maximal, incluso si hay maximales en grados menores.
Por eso también queda excluida una reducción artiniana monomial con ese vector en tres variables.
Cualquier realización monomial del vector requiere añadir generadores comparados con esas $b$ imágenes.
El argumento tampoco descarta degeneraciones que aumenten el número de generadores.

[Control por fronteras de divisores](generadores_minimos.py) · [Registro](generadores_minimos.log)

[Auditoría por particiones planas](../geometry/rev_generadores.py) · [Registro independiente](../geometry/rev_generadores.log)
