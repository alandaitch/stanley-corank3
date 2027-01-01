# Revisión de árboles con rectas compartidas

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

Revisión matemática independiente de [Árboles con rectas](ARBOLES_RECTAS.md), sin leer programas del autor. Usé el teorema de tres pesos y D′, sin repetir sus revisiones.

## Ronda 1. Parámetros

Para cada bolsa y cada enlace se tiene $\sigma\ge r\ge2\mu$, por lo que $K\ge\sigma/2$. La otra desigualdad da $K\le\rho$, luego la amplitud de las masas no supera $K_*$. En un enlace de tres o más puntos el máximo que puede alcanzar una letra es $r-(k_R-1)\mu\le\sigma-2\mu<K$. El sobrepeso de todo el enlace respecto de sus $k_R$ mínimos cabe en $\rho-K\le\mu$. Ninguna letra excede así $2\mu$ ni la suma de las demás, luego tampoco excede $r/2$. La exigencia separada para pares cubre justamente el caso en que esta última comparación no es forzosa.

En las especializaciones de tamaño fijo comprobé $k_R\mu+\rho-r\ge2k_R m-\sigma$. Para el ejemplo de una terna y un par de igual masa $3m$ se tiene máximo $2m$ y el par no lo usa. Los enlaces de tamaño al menos cuatro pertenecen a la clase mínima por la hipótesis sobre rectas largas.

## Ronda 2. Las caras iniciales

Para cada enlace se puede elegir la copia de peso máximo que representa la última posición fuera de él. Esto solo selecciona identidades en la lista para la cara. Tras la primera emisión se guarda el número de letras del enlace. Cada nueva letra permite emitir una sin perder ningún miembro del enlace ya retenido. Las letras retenidas que faltaría reemplazar no superan a ninguna de las pendientes. Así el déficit $b-K-r+\tau$ está entre cero y $\mu$ incluso en ambos extremos del intervalo de parámetros. La primera letra basta para el primer umbral.

En la pila de tres pesos, las losas con escalera no vacía tienen dos partes o más, cada una de peso al menos $\mu$. Esto da las dos cotas estrictas de la nota. Para la base monocroma, en D′ se usa $k=c-L$ al tomar una recta máxima de tamaño $L$ y la coordenada de pisos recorre desde cero hasta $k-1$ como máximo. La dilatación y los traslados por los espesores posteriores dan las tres anchuras en la fórmula del §4. Con $l+1\le c-L$, $i+j+l=c-3$ se verifica $c-l-1\ge\max(L,i+2,j+2)$. Los índices usados por las dos proyecciones quedan entonces entre $k_R$ y $n-1$ incluso si se trata solo de la clase inicial. No hace falta que los cortes testigos de las dos proyecciones coincidan. Las piezas vacías no imponen desigualdades.

## Ronda 3. Transporte

La propiedad de subárbol obliga a que el solapamiento entre la rama y lo ya unido sea la intersección declarada. Como cada recta no ordinaria está en una bolsa, no aparece ninguna que use ambos exclusivos. En el pegado ambas caras tienen vacío al final. [Dos caras, §4](DOS_CARAS_ARBOL.md) garantiza la primera cara concatenada, con la letra inicial de la rama y su masa $v$.

Para la otra cara, al terminar de leer $U$ se omitió exactamente $R\setminus S$. La masa nueva requerida de la segunda lista es $d_{S\setminus R}+\tau-s$. Si es no positiva no se ha usado ninguna letra. Si supera $d_{S\setminus R}$ se ha tomado del hijo exactamente el prefijo que alcanza $\tau-s$ por primera vez. La condición inicial heredada del hijo cubre sus letras con el mismo $v$ de la nueva primera cara. Para umbrales no positivos el exceso no supera $r-\tau$ y cuando son positivos no supera el último peso usado. Los testigos se conservan aunque varias letras omitidas sean seguidas o no se omita ninguna.

La fórmula del rectángulo y $b\ge v$ dan el límite superior en la zona central y en la parte de $A$. En la copia de $B$ el corte requerido debe superar estrictamente $\tau-s$. Todo corte perdido por adelantar letras es menor que ese umbral. El corte que lo alcanza se conserva al final del recorrido de $U$, aun si coincide con el umbral. Si $\tau<s$ y el corte de $B$ puede ser cero, este también se conserva después de completar $S\setminus R$. Se obtiene exactamente el desplazamiento de $a$ en la coordenada pedida. De este modo la misma construcción mantiene los datos necesarios para todos los enlaces pendientes sin imponerles igual cardinalidad.

Dictamen favorable a ambos enunciados.
