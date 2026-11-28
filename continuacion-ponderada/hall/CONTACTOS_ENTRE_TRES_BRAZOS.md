# Tres brazos con triples entre sus extremos

Sea F un núcleo simple de rango tres, con al menos dos puntos.
Sean A₁,A₂,A₃ tres listas no vacías de clases adicionales.
Sus pesos son enteros positivos arbitrarios.
Cada lista ordena sus clases en sentido de eliminación.
Llamamos terminal a la última clase de cada lista.

Pedimos una pila ponderada para cada brazo aislado, con ese orden de eliminación.
Precisamente, cada fila ordena los grupos reales posteriores del centro eliminado.
Todo corte posterior c encuentra un corte anterior en [c,c+w], donde w es el peso recién eliminado al comparar filas en orden inverso.
En esta frase, w corresponde al centro de la fila de c.
Permitimos filas sin cortes y listas inicialmente colineales.

Cada recta larga está dentro de F, dentro de un brazo, o es una triple especial.
Una triple especial tiene un punto de F y dos puntos de brazos distintos.
Al menos uno de esos dos debe ser terminal en su brazo.

**Teorema.** Bajo estas condiciones, el h-vector dual admite un ideal monomial puro.
Los tres pesos totales de los brazos pueden crecer independientemente.
Los tamaños y pesos de sus rectas internas no llevan cota numérica.

## Las tres pilas locales

Escribamos C=|F| y Tᵢ para la masa del brazo i.
La suma total será W=C+T₁+T₂+T₃.
Tomemos cualquier certificado puro del núcleo por el teorema de dual simple.
Al considerar F∪Aᵢ, cada punto del brazo forma grupos individuales con los puntos del núcleo.
En cada fila local ponemos una unidad, la composición nativa del brazo y C−1 unidades.
Todas las fronteras de las unidades iniciales permanecen.
Las finales se trasladan por la masa añadida en la incorporación.
Los cortes nativos quedan anidados por hipótesis, incluso los extremos cero y total.
En la primera fila sólo existen las unidades del núcleo.
Su escalera contiene la proyección del certificado simple por la cota de grado C−3.
Resulta una pila local Iᵢ con dirección normal i.
Por encima de Tᵢ contiene exactamente el núcleo trasladado.
En una franja cuya clase u termina en P, su pared tiene masa C+Tᵢ−P.
Ambas secciones axiales admiten exactamente las anchuras de uno hasta C+Tᵢ−P−1.
Los dos extremos unitarios de su composición dan esta última igualdad.

## Regiones

Una coordenada i es baja cuando su exponente es menor que Tᵢ.
Usamos el [pegado por brazos](NUCLEO_COMUN_DE_TRES_BRAZOS.md), cambiando las columnas mixtas.

Sin coordenadas bajas, trasladamos el núcleo por los tres Tᵢ.
Con sólo i baja, trasladamos Iᵢ por los otros dos Tⱼ y restringimos a esa franja.
Con tres bajas, incluimos toda la caja.
Con dos bajas i,j, llamamos u,v a las etiquetas de sus franjas.
Sean P,Q sus extremos derechos, medidos acumulando pesos.
Sea g=1 si u,v participan juntos en una triple especial, y g=0 en otro caso.
La tercera coordenada k, descontado Tₖ, admite la altura
$$R=C+Tᵢ−P+Tⱼ−Q−g.$$

Cada soporte generador se clasifica por su primera clase presente de cada brazo.
Cuando toca exactamente i,j, las posibles clases adicionales pesan C+Tᵢ−P+Tⱼ−Q.
Para generar debe incluir alguna fuera de la recta determinada por u,v.
Esa recta descuenta exactamente g entre las clases permitidas.
Su contribución es el producto de los intervalos de u,v y [R].
Los brazos ausentes y los prefijos excluidos aportan sus traslaciones.
Los soportes con tres brazos siempre generan, pues ninguna triple arcoíris es colineal.
Los demás aportan los ideales locales o el núcleo.
Así el histograma de las regiones coincide con todo el h-vector.

## Cierre y pureza

R no aumenta al avanzar cualquiera de sus dos franjas.
La masa perdida es positiva y la corrección g cambia a lo sumo uno.
En el cruce desde una región local a dos bajas, la nueva etiqueta es terminal.
La anchura axial local es hasta C+Tᵢ−P−1, mientras la columna admite C+Tᵢ−P−g.
Esto garantiza cierre en ambas direcciones de cruce.
Los demás cruces quedan cubiertos por las pilas locales y la caja baja completa.

Si g=0, la esquina mixta tiene anchos P,Q,Tₖ+R.
Su grado es W−3. Cuando g=1, alguna etiqueta es terminal, digamos u.
Al incrementar su coordenada desde Tᵢ−1 hasta Tᵢ, alcanzamos la pared de v.
En esa pared, la coordenada i vale cero después de descontar Tᵢ.
La sección axial restante tiene exactamente C+Tⱼ−Q−1 posiciones, que son R.
Por eso la esquina mixta alcanza un monomio local de grado superior.
Todos los maximales de las regiones locales alcanzan grado W−3.
La caja de tres bajas también alcanza una columna mixta, pues C−1>0.
Queda demostrada la pureza. □

## Alcance del requisito terminal

Sean tres brazos de dos puntos, todos de peso dos.
Tomemos tres puntos unitarios independientes en F.
La única triple especial usa las primeras etiquetas de dos brazos y un punto de F.
En su columna conjunta, R=3+2+2−1=6.
La esquina tiene exponentes (1,1,9), pues el tercer brazo pesa cuatro.
El grado total allí es 11, mientras W−3=12.
Ambas franjas siguientes bajan la altura a cinco.
Tampoco puede aumentarse el tercer exponente.
Esa esquina es maximal prematuramente. La geometría sí admite otros certificados.

El [ensayo](brazos_con_contactos.py) reconstruyó las regiones en 110 espacios verdaderos.
Incluyó 1.125 contactos y 1.742.940 monomios. [Registro](brazos_con_contactos.log).
