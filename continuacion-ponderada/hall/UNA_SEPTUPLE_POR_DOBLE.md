# Una recta de masa siete por clase doble

**Teorema.** Sea N una matroide de rango tres, sin lazos.
Cada recta que contiene una clase múltiple tiene masa total hasta siete.
Cada clase doble pertenece a lo sumo a una recta de masa siete.
Entonces el h-vector de la dual es una O-sucesión pura.
Las rectas formadas por clases unitarias tienen longitud arbitraria.

La demostración emplea un criterio más general sobre composiciones enteras.
Una composición es una lista de enteros positivos.
Sus cortes son las sumas parciales propias y no vacías.

**Lema.** Fijemos un entero u≥2 menor o igual que cada multiplicidad no unitaria.
En la contracción por cada clase múltiple, toda parte tiene masa hasta 2u+1.
Fijemos D entre u+2 y 2u+1, inclusive.
Cada parte superior a u+1 pesa al menos D.
A lo sumo una parte por centro supera D.
Llamamos grande a una parte de masa al menos D.
Estas condiciones pasan a las restricciones. Perder otro centro deja a lo sumo u+1.
Sean H su cantidad, y m la menor grande, con m=0 si H=0.
Eliminamos sucesivamente un centro q minimizando lexicográficamente (H,w_q+m), recalculado en cada restricción.
Invertimos ese orden para incorporar los centros.
En cada contracción dejamos una parte máxima al final.
Ordenamos las restantes por masa no creciente.
Cada corte c de la fila anterior encuentra un corte nuevo en [c,c+w_p].
Aquí p es el centro de la fila anterior.

**Demostración.** Sea q el centro nuevo, y p el anterior.
Denotemos H,H' las cantidades de grandes en las filas de q,p, respectivamente.
Cuando eliminamos q, p pertenecía a la misma restricción.
Su cantidad anterior de grandes era al menos H por la regla de elección.
Sólo cambia el grupo determinado por p y q.
Puede desaparecer o encogerse. Por tanto, H≤H'+1.

Si H=H'+1, ambas cantidades eran H antes de eliminar q.
El grupo que se encogió tenía peso g, y queda una parte h=g−w_q.
Se permite h=0 si desaparece íntegramente.
Tenemos h≤u+1, pues g≤2u+1 y w_q≥u.
Por el desempate, w_q+m≤w_p+g. Así m≤w_p+h.

Sea M el máximo de la fila nueva, M' el antiguo.
Cuando H'>0, vale M'≥u+2, y por tanto M≤M'+w_p.
Cuando H'=0 y H>0, necesariamente H=1; entonces M=m≤w_p+h≤w_p+M'.
Si H=0, M≤u+1≤M'+w_p.
La última desigualdad sólo requiere que la fila antigua contenga una parte.
Sea S su masa total. La nueva fila tiene masa S+w_p.
Así cada corte antiguo satisface c≤S−M'≤S+w_p−M.
Esta última cantidad es la última frontera nueva antes del máximo final.

Los primeros P=max(H−1,0) grupos nuevos tienen peso exactamente D.
La hipótesis permite un solo grupo superior; ése ocupa el extremo final.
Los demás grupos interiores tienen peso a lo sumo u+1.
Definamos P'=max(H'−1,0) análogamente.
Hasta min(P,P') bloques, los cortes coinciden.
Si P>P', hay exactamente un bloque inicial nuevo adicional.
En ese caso H=H'+1≥2 y m=D.
Todo corte antiguo posterior a los bloques comunes avanza al menos h.
En efecto, si h>0, permanece entre las partes pequeñas antiguas.
Una grande ocupa el extremo antiguo y las pequeñas restantes están ordenadas por masa decreciente.
Por ello, cualquier corte antiguo dentro del bloque adicional alcanza su extremo mediante w_p.
Tras el prefijo inicial, cualquier hueco interior mide a lo sumo u+1.
Su extremo derecho queda a distancia a lo sumo u de cualquier posición interior entera.
La desigualdad entre los cortes finales evita cualquier desborde.
Si la fila antigua carece de cortes, no hay ventanas que verificar. □

**Paso al ideal.** Un corte c de la fila antigua determina anchos (c,S−c).
La nueva escalera contiene esa caja plana exactamente cuando aparece un corte en [c,c+w_p].
Cada incorporación agrega cajas con todos los cortes de la nueva fila.
Traslada verticalmente el ideal anterior por la masa del centro incorporado.
La inclusión de sus proyecciones garantiza cierre; los máximos tienen el mismo grado.
La identidad de eliminación y contracción da el h-vector buscado.
Véase el [lema de pegado](../raiz/MARCAS.md).

Necesitamos iniciar la construcción con la fila ordenada indicada.
Si las unitarias tienen rango tres, agregamos el primer centro a ese núcleo.
Su grupo mayor queda último; los restantes decrecen.
En el teorema tomamos u=2 y D=4. Para una clase doble, las partes pesan hasta cinco.
A lo sumo una pesa cinco. Para pesos superiores, todas pesan hasta cuatro.
Por tanto, el tercer rayo del núcleo tiene longitud hasta cuatro.
El [teorema del tercer rayo](../geometry/TERCER_RAYO_CUATRO.md) construye esa escalera prescrita.
Detallamos la frontera donde la exterior máxima tiene siete puntos.
Si el tercer rayo mide menos de cuatro, rige el [caso previo](../geometry/TERCER_RAYO_TRES.md).
De otro modo, sean r≥B los rayos máximos, n los rayos con al menos cuatro puntos.
Aquí B=4 y r pertenece a {4,5}. Sean s el número de rayos y W su masa.
Ante un fallo lateral, el [argumento del tercer rayo](../geometry/TERCER_RAYO_CUATRO.md) da
$$T≤3n-r-4,\qquad U=W-7≥r+B+3n-8+(s-7).$$
Aquí T suma las cantidades (ℓ−3)⁺ de las exteriores, exceptuando una máxima.
Entonces U−r≥T+4. El lema citado empaqueta los triángulos secundarios detrás del principal.
Cada punto ajeno a la máxima aporta al menos seis parejas transversales con ella.
Cada secundaria de tamaño ℓ≥4 usa a lo sumo 6(ℓ−3) parejas.
Por tanto, $e_2+3e_3≥6(U-T)≥48+6(s-7)≥3(s-1)$.
El [criterio exterior a los triángulos](../geometry/TRIANGULOS_DISJUNTOS.md) completa las marcas.
Con exterior máxima hasta seis sirve cualquier orden de rayos.
Esta verificación extiende la [semilla de masa seis](../geometry/FONDO_LIBRE_Y_MASA_SEIS.md).
Si faltan tres rayos basta el mismo criterio con longitudes faltantes cero.
Si las unitarias tienen rango menor, esperamos la primera incorporación que alcance rango tres.
El rango previo vale dos y el nuevo centro está fuera de esa recta.
Su contracción restringida tiene las mismas clases paralelas que el núcleo anterior.
La escalera con el orden elegido, multiplicada por el intervalo del centro, da el ideal.
Así comienza la inducción también con núcleo unitario vacío.
Cuando todos los pesos son uno se aplica el resultado de dual simple. □

El lema general sirve siempre que pueda construirse la primera escalera ordenada.

El [control de incidencias](una_septuple_por_doble.py) reconstruyó 240 espacios y 2.100 pisos.
Incluyó 27 espacios con una recta unitaria larga.
Verificó 3.765.378 monomios y 480 incrementos del número de grandes. [Registro](una_septuple_por_doble.log).
El [control independiente](../local/rev_maximo_fila.py) reconstruyó 781 espacios, contando 3.323.691 monomios.
Verificó 60.398 ventanas y 727 incrementos críticos. [Registro](../local/rev_maximo_fila.log).
