# Dos pesos arbitrarios en el plano proyectivo de orden tres

**Teorema computacional.** Asignemos a cada punto de $PG(2,3)$ uno de dos pesos enteros positivos.
Los dos valores y el subconjunto elegido son arbitrarios.
El vector $h$ del dual es una O-sucesión pura.

**Prueba.** Escribamos $A\ge B>0$, con $H$ el conjunto de puntos que pesan $A$.
Las sumas de pesos dependen, tras dividir por $B$, sólo de $r=A/B\ge1$.

Una pila certificada consiste en centros sucesivos $p_i$ y sus grupos exteriores ordenados.
En cada paso retiramos $p_i$ del conjunto presente.
Los grupos son las intersecciones no vacías de sus rectas con el conjunto restante.
La última eliminación debe dejar un conjunto de rango dos.
Tomamos entonces el producto de su escalera por una columna del peso del último centro.
Al volver hacia los centros anteriores, sus escaleras se apilan según el criterio de CAMINOS.
El certificado sólo requiere las inclusiones entre escaleras consecutivas.

Más precisamente, llamemos $w$ al peso del centro de la escalera superior.
Para cada corte interno superior $c$ se debe encontrar un corte inferior $d$ con
$$c\le d\le c+w.$$
Estas desigualdades expresan exactamente la dominación de la esquina superior correspondiente.
Se comprueban directamente en cada piso.
Un certificado que las cumple construye un ideal puro con el polinomio matroidal indicado.

Sea $h=|H|$ y $u=13-h$.
Cada expresión $c,d,c+w$ es la suma de un subconjunto de las trece clases.
El centro no interviene en sus propios grupos, por lo que $c+w$ tampoco repite clases.
Después de dividir por $B$, cada corte comparado tiene forma $ir+j$,
con $0\le i\le h$ y $0\le j\le u$.
Por tanto el signo de cualquier comparación sólo cambia en una fracción
$$r=b/a,\qquad 1\le a\le h,\quad 1\le b\le u.$$
Las comparaciones constantes nunca cambian de signo.
Consideramos todas esas fracciones mayores o iguales a uno e incluimos uno.
Los intervalos abiertos consecutivos y la semirrecta final cubren los valores no críticos.
Validar una pila en un punto interior vale en todo su intervalo.
Las desigualdades son cerradas, por lo que también valen en sus extremos finitos.

pg_ternario_binario.py representa los trece puntos con vectores normalizados sobre $\mathbf F_3$.
Sus rectas son los núcleos de las trece formas lineales proyectivas.
El código genera órbitas de subconjuntos mediante cuatro transformaciones proyectivas.
Antes verifica que cada permutación conserva todo el conjunto de rectas.
No se necesita que estas transformaciones generen el grupo completo.
Solamente usamos equivalencias certificadas y la cobertura efectiva de las $2^{13}$ asignaciones.

Para cada representante y cada intervalo se toma una razón racional interior.
Se prueban centros y órdenes hasta obtener una pila.
El archivo pg_ternario_binario_certificados.json guarda cada pila usada.
La prueba sólo necesita verificar los certificados encontrados.
Se comprueban todos los grupos desde las incidencias y todas las comparaciones entre cortes.
También se comprueba que el conjunto final esté contenido en una recta.
Antes de esa última eliminación, el centro está fuera de esa recta.
En efecto, cada grupo restante tiene al menos dos direcciones distintas durante la pila.
El verificador independiente controla directamente cada rango necesario.

Se obtuvieron 30 órbitas que cubren 8.192 subconjuntos rotulados.
Sus 367 intervalos admiten pilas verificadas.
Esto cubre todos los pesos del enunciado. ∎

En pesos uno y dos, este ejemplo también controla el límite del tablero delgado.
En el plano hay doce rectas secundarias y cuatro rectas por punto.
Por consiguiente $b'=12-3|H|$. Es negativo para $|H|\ge5$.
Las pilas encontradas siguen funcionando en todos esos casos.

La revisión independiente rev_pg_dos_pesos.py reconstruyó 5.616 transformaciones proyectivas.
Comprobó 116 razones en cada representante, con 3.480 verificaciones de pilas.

## El plano de orden cuatro

El mismo argumento vale para $PG(2,4)$, con 21 puntos y 21 rectas.
pg_cuaternario_binario.py representa $\mathbf F_4$ usando $X^2+X+1$.
Usa transformaciones proyectivas y el automorfismo de Frobenius.
Verifica que cada transformación preserve todas las rectas.
Las comparaciones de cortes sólo cambian entre razones con coeficientes de hasta 21.

Las 2.097.152 rotulaciones se reparten entre 158 órbitas.
Los 5.206 intervalos de razones tienen pilas explícitas.
Se guardan en pg_cuaternario_binario_certificados.json.
La verificación de cada pila es idéntica a la del plano ternario.
Así el dual de $PG(2,4)$ cumple la conjetura para dos pesos arbitrarios.
