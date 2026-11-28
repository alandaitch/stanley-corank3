# Cantidad ilimitada de bloques de seis y tres centros independientes

**Teorema.** Consideremos los tres centros de TRES_CENTROS_SEIS_EXTERIORES.md.
El núcleo exterior se divide en bloques de seis puntos.
Cada centro empareja perfectamente cada bloque y ninguna pareja tiene dos colores.
No hay otras rectas largas. Todos los pesos son enteros positivos arbitrarios.
Entonces el vector h del dual admite un ideal puro.

Tres matchings perfectos fijan, en cada bloque, tres escaleras con dos cortes interiores.
Buscamos los órdenes π,τ del lema DOS_ORDENES_UNIFORMES.md.
Para cada frontera después de un número par de posiciones, escribimos P,T los prefijos respectivos.
Denotamos por a,b,c los prefijos de grupos en XZ, XY e YZ.
Denotemos por u el último punto hasta esa frontera en π.
Sea v el siguiente punto después de esa frontera en τ.
Sea M el peso del último punto global en τ; sea N el primero en π.
Como en la prueba de seis exteriores, bastan tres condiciones en todas las fronteras interiores:
$$
P\le a\le T,\qquad
0\le b-P\le M-w_u,\qquad 0\le T-c\le N-w_v. \tag{1}
$$
En las fronteras de extremos globales no se exige condición alguna.
También podemos concatenar dos listas de seis en ambas permutaciones.
Los puntos de listas distintas nunca forman inversiones nuevas.

**Controles locales básicos.** Numeremos los pesos de cada bloque por w_0≤⋯≤w_5.
La enumeración de seis_dos_ordenes.py con argumento orientado establece la afirmación siguiente.
Para cualesquiera tres colores con planos fijados de antemano existe un certificado con π inicial w_5.
Comprueba 480 ternas ordenadas por 286 extensiones lineales, o sea 137.280 casos.
También podemos imponer τ final w_5, intercambiando X y Z y revirtiendo las permutaciones.
Concretamente, π pasa al reverso de τ y τ al reverso de π.
La condición de sucesores invertidos queda exactamente igual.
Se intercambian las paredes XY e YZ y la pared XZ invierte sus grupos.

Elijamos como bloque principal uno que contenga el mayor peso de todo el núcleo.
Sin bloques restantes basta el teorema local.
Sea R el mayor peso presente en los bloques restantes.
Sus órdenes podrán seleccionarse después de asignar los planos a los colores.

**Separación.** En la cara principal exigimos π inicial w_5.
Buscamos un certificado ordinario con τ final w_j y último peso de π a lo sumo w_j.
Entonces podemos concatenar todos los demás bloques cuando R≥w_j.
Conservamos primero el principal y ponemos último otro bloque que contenga R.
En este último exigimos τ final R. Los demás admiten cualquier solución local.
Así N=w_5 y M=R.
Para los bloques interiores y finales dominan sus presupuestos locales.
En el principal, R≥w_j domina igualmente su presupuesto local.
En cada frontera entre bloques, a=b=c=P=T.
La desigualdad (1) allí sólo exige w_u≤M y w_v≤N.
Para el último punto de π principal esto sigue de su condición explícita.
El resto de los extremos corresponde a pesos hasta R.

**Inserción.** En el principal pedimos π inicial y τ final iguales a w_5,w_4 en algún orden.
Denotemos respectivamente sus pesos por N,M.
En una frontera interior exigimos que ambos prefijos contengan exactamente los mismos puntos principales.
En esa frontera pedimos además
$$ b-P\le M-R,\qquad T-c\le N-R. \tag{2}$$
Insertemos en esa frontera bloques completos, en ambos órdenes y en las tres paredes.
La igualdad de conjuntos iniciales evita toda nueva inversión con cada punto principal.
Tampoco existen inversiones entre distintos bloques insertados.
Para las inversiones antiguas del principal tampoco cambia ninguna comparación.
El test lineal de (1) sigue válido antes y después de las inserciones.
Al interior de cada bloque insertado, la primera desigualdad suma dos desigualdades de contención.
En la segunda, el desfase anterior de la frontera es b−P≤M−R.
La parte insertada aporta hasta R−w_u por su certificado local.
La tercera desigualdad se demuestra de igual modo.
En las dos fronteras extremas de la inserción se usa (2) para los vecinos nuevos.
Para los vecinos antiguos subsisten las antiguas cotas de (1).
Así la inserción admite cualquier cantidad de bloques con pesos máximos hasta R.

**Cuatro ensayos finitos.** La asignación de colores del principal puede elegirse libremente.
Hay 80 ternas no ordenadas disjuntas, y 286 extensiones de las comparaciones entre pares.
En total son 22.880 casos.
El ensayo de separación con j=3 cubre todos.
El ensayo de inserción con R=w_2 también cubre todos.
En este ensayo se verifica (2) sobre los rayos enteros descritos abajo.
Por ello bastan ambos ensayos en los rangos R≥w_3 y R≤w_2.

Cuando w_2≤R≤w_3 empleamos dos ensayos adicionales.
El ensayo de separación con j=2 deja 1.340 casos.
El ensayo de inserción con R=w_3 deja 5.451 casos.
Los dos conjuntos de casos faltantes son disjuntos.
Dentro de cualquier cámara, uno de esos dos certificados alcanza todo el rango restante.

**Rayos para el último ensayo.** Las comparaciones suplementarias de (2) enfrentan masas cardinalmente iguales.
Así podemos restar w_0 a los seis pesos.
Usemos las cinco diferencias no negativas δ_i=w_(i+1)−w_i.
Toda pared de una cámara proviene de un δ_i nulo o dos sumas de parejas iguales.
Para cuatro índices i<j<k<l sólo puede cambiar el orden entre w_i+w_l y w_j+w_k.
Los demás órdenes respectivos están fijados por sus coordenadas.
Por tanto hay cinco hiperplanos coordenados y quince comparaciones adicionales.
Las cámaras cerradas son conos poliedrales racionales, contenidos en el ortante no negativo.
Cada rayo extremo proviene de cuatro hiperplanos independientes en estas cinco dimensiones.
Enumerar las cuádruplas, tomar el vector de cofactores y normalizar produce 40 rayos candidatos.
Para cada cámara retenemos todos los candidatos que satisfacen sus comparaciones.
Esta lista contiene sus rayos extremos. El cono es apuntado y generado por ellos.
Basta verificar cada desigualdad extra sobre todos los rayos retenidos.
El vector nulo verifica automáticamente las comparaciones homogéneas.
En los casos que no requieren (2) usamos directamente las 286 comparaciones abstractas.
Los empates admiten cualquier desempate compatible; las desigualdades probadas son cerradas.

**Reproducción.** Ejecutar primero `python3 seis_pares_orden.py`.
Ejecutar después `python3 seis_dos_ordenes.py orientado` y `python3 concatena_seis.py`.
El último programa ejecuta las dos implementaciones de ensayos y verifica su conjunción.
Las cuatro comparaciones registradas completan la prueba. ∎
