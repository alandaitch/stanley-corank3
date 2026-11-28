# Hasta seis exteriores sin restricciones sobre las multiplicidades

**Teorema.** Consideremos tres centros independientes en un espacio lineal de rango tres.
Cada recta larga contiene exactamente un centro y dos puntos exteriores.
Supongamos que existen hasta seis exteriores. Todos los pesos pueden ser distintos.
El vector h del dual admite un ideal puro con alguna coordenada centrada.

Una coordenada está centrada si su proyección realiza una escalera de una contracción puntual.
Se exige que sus partes correspondan a las clases de esa contracción.

**Completación.** Si faltan exteriores, añadimos puntos auxiliares de peso cero hasta completar seis.
Los numeramos de 0 a 5 por peso no decreciente.
Cada centro agrupa un matching sobre ellos.
Completamos cada matching por aristas virtuales hasta tres parejas.
Todas las escaleras geométricas se recuperan refinando las parejas virtuales.
Suprimir pesos nulos únicamente elimina cortes repetidos o impropios.

**Test de paredes.** Usemos DOS_ORDENES_UNIFORMES.md con seis puntos.
En esta prueba P_i,T_i son prefijos según π,τ.
Tomemos tres cortes de ordenaciones de pares; cada lista tiene dos cortes interiores.
Denotemos sus acumulados por a_j,b_j,c_j, con j=1,2.
Las caras respectivas son XZ, XY, YZ.
Las tres proyecciones caben si se cumplen
$$
P_{2j}\le a_j\le T_{2j},\qquad
P_{2j}\le b_j\le P_{2j-1}+w_{\tau_6},\qquad
T_{2j+1}-w_{\pi_1}\le c_j\le T_{2j}.
$$
En XZ se requiere un corte en [P_i,T_k] para i<k.
Alcanza k=i+1. El corte a_j cubre i=2j−1 y 2j.
En XY las ventanas son [P_i,P_i+W−T_k].
Su ancho mínimo ocurre en k=5 y vale el último peso de τ.
El corte b_j cubre los dos índices indicados.
En YZ las ventanas valen [T_k−P_i,T_k].
La más angosta usa i=1. El corte c_j cubre k=2j y 2j+1.
Para cajas de anchuras positivas, un corte que las contiene siempre es propio.
Por eso podemos conservar auxiliaries de masa nula durante la prueba.

**Comparaciones finitas.** Cada comparación enfrenta dos subconjuntos de dos o cuatro elementos.
En efecto, τ_6 ocupa una de las dos últimas posiciones de π.
Los sucesores de τ_6 en π deben precederlo en τ.
Análogamente π_1 ocupa una de las dos primeras posiciones de τ.
Por tanto, en los dos extremos modificados se añade o quita un elemento efectivamente.
Por complemento, comparar cuatro elementos también equivale a comparar dos.

Los 15 pares (i,j) llevan el orden parcial coordenado.
Si i≤k y j≤l, sus pesos satisfacen w_i+w_j≤w_k+w_l.
Cualquier orden de sumas reales admite un desempate que extiende ese orden parcial.
Existen 286 extensiones lineales.
Se enumeran agregando cada par cuyos predecesores ya fueron incorporados.
Cada elección da un orden de todos los pares y sus comparaciones de complementos.

Existen 15 matchings perfectos y 680 ternas no ordenadas, permitiendo repetición.
Los archivos seis_pares_orden.py y seis_dos_ordenes.py verifican dichas ternas y extensiones.
Primero se ensayan los órdenes idénticos π=τ.
Después se consideran las permutaciones π y los órdenes relativos τ admitidos por el lema.
Para cada orden, cada matching y cada plano prueban las seis permutaciones de sus parejas.
La asignación de matchings a planos se permuta independientemente.
Las 286 extensiones se representan por bits; un bit vale uno cuando verifica todas las desigualdades.
Las disyunciones entre opciones usan la unión de los bits correspondientes.
Quedan cubiertas 670 ternas en sus 286 extensiones.
Sólo restan diez ternas. En todas, los tres matchings contienen la pareja (4,5).
La enumeración verifica esto por igualdad exacta con el conjunto de combinaciones esperado.
Así quedan incluidos todos los pesos y todos sus posibles empates.

Cuando existe certificado, los tres diagramas acotan la semilla del núcleo uniforme.
El cubo de CUBO.md produce el ideal requerido.
Cada coordenada normal a un centro es centrada.
En efecto, proyectemos sobre el plano de los otros dos centros.
Su escalera pone el primero de esos centros al comienzo y el otro al final.
En medio coloca los grupos de la pared del centro normal.
La región con ese centro bajo alcanza cada esquina de dicha escalera.
Las demás regiones quedan incluidas por las compatibilidades del cubo.
Esto también se ve directamente en los umbrales de las otras dos coordenadas.
No hay exteriores en las rectas entre centros, por hipótesis.

**Diez excepciones auxiliares.** En cada una, los dos exteriores mayores sólo pueden emparejarse entre sí.
Ambos pertenecen a los tres arcos virtuales (4,5).
En la incidencia genuina hay como máximo una triple que contenga a los dos.
Ninguna otra triple los contiene.
Quitemos esos puntos y obtengamos por inducción una realización centrada.
Si faltaban puntos, ambos mayores siguen siendo auténticos mientras queden al menos tres exteriores.
Reincorporemos uno libremente.
El lema de extensión de CAMINOS.md produce una realización centrada en el nuevo punto.
El segundo puede ser libre, o principal sobre su recta con el centro verdadero correspondiente.
El mismo lema completa la incorporación y preserva algún centro.
Con hasta dos exteriores se aplica directamente ese argumento sobre la base original.
Su producto de intervalos tiene una coordenada centrada en cada centro.
Esta inducción completa la prueba. ∎

**Reproducción.** Desde este directorio ejecutar consecutivamente
`python3 seis_pares_orden.py` y `python3 seis_dos_ordenes.py`.
El primer archivo genera seis_pares_faltan.txt, utilizado por la segunda verificación.
Los registros respectivos incluyen los conteos y la comprobación de las excepciones.
