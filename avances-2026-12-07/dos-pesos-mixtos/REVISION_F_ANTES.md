# Revisión independiente de Un punto de peso libre antes de los grupos de centros

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.**

## Ronda 1

Dictamen favorable para F_ANTES.md. Revisé el argumento a mano, sin consultar programas de autor. Tomo como resultados previos D′, §§4 y 6, y Pared de H, §1. No reproduje la verificación finita de Cierre de H en que se apoya este último lema.

### La cara inicial

En una escalera de masa $D$ la altura sobre $z$ es $D-e$ para el menor corte $e>z$, con altura cero si solo queda el extremo $D$. Cuando $z<\alpha$, el peor caso es fusionar $f$ y la primera $C$. Da precisamente $D-(\alpha+\gamma)=(c-1)\gamma$. Cuando $z\ge\alpha$ y $j=\lfloor(z-\alpha)/\gamma\rfloor$, la condición (1) implica $0\le j\le c-3$. Uno de los cortes en $\alpha+(j+1)\gamma,\alpha+(j+2)\gamma$ sobrevive, pues las fusiones son disjuntas. Queda altura al menos $(c-j-2)\gamma$, estrictamente mayor que $y$. El argumento no compara $\alpha$ con $\gamma$.

En la versión manual la proyección de la pieza de $C$ entra en la escalera de los rayos de $f$ por el mismo cálculo en unidades, sin $f$ al comienzo de la palabra. El grado de D′ garantiza la cota para dos coordenadas cualesquiera. Cada esquina de la escalera tiene grado $c\gamma-2$ y su altura en $z$ aporta $\alpha-1$. Los maximales trasladados tienen grado $c\gamma-3+\alpha$. La inserción por soportes da la serie incluso si desaparece la pieza de $C$.

Para rayos mayores y $C$ de rango tres, Pared de H tiene las hipótesis exactas al tomar $p=f$ y como base $C$ sin dilatar. Basta la proyección y la cobertura de maximales deficientes. Un maximal de grado $g$ de la pared pasa al grado $\gamma g+2(\gamma-1)$. La desigualdad estricta respecto de $c\gamma-2$ equivale a $g<c-2$. La cobertura de su celda unitaria implica cobertura del bloque entero por proyección tras dilatar. Por eso, aun en $z=\alpha-1$, ningún punto de ese bloque origina un maximal nuevo de grado bajo. La serie de la pared tiene grado a lo sumo $c-2$ antes de dilatar, de donde sale la altura usada en el primer tramo de (1).

Si $Q$ tiene rango menor que tres no hay generadores de rango tres y se inicia con ideal vacío. Si $Q$ tiene rango tres y $C$ rango menor, $C$ tiene rango dos y $f$ es exterior a su recta, de modo que la versión manual sí se aplica. En particular para $c=1$ no se necesita una cara con altura positiva, y para $c=2$ solo puede contribuir el primer tramo de (1).

### Las filas siguientes

En cada fila basta que se realicen los pesos de los rayos. La etiqueta de la pareja eventual de $f$ puede cambiar con el centro ya que todas las $C$ pesan lo mismo. Los cortes de cualquier fila pertenecen a la palabra desplegada común. Si se pierde uno, su siguiente corte está exactamente a distancia $\gamma$, también cuando la pareja nueva empieza por $f$. El signo es positivo en todas las transiciones y se usa el peso del centro saliente. En particular el último centro de un grupo colineal final no necesita la cota.

Apliqué directamente el argumento de A_INTERNA, §§2–5, sustituyendo solo la construcción de la base y sus ventanas. No se necesita el orden por números de mixtas ni la cota por el mayor peso del núcleo de aquel enunciado. El bloque activo comienza siempre a distancia $D$ del origen. Los bloques terminados se desplazan exactamente por el peso insertado. Al cerrar un grupo colineal pasan los extremos de la única parte, incluso vacía. En el de peso común los cortes son múltiplos del peso y se conservan al desplegar. D′ en orden inverso y completado hasta masa cero da las ventanas internas y la serie del grupo. Una escalera local vacía no permite eliminar su masa de la concatenación.

Al deshacer las rectas internas de $B$ solo cambia el carácter generador de soportes enteramente contenidos en el grupo afectado. Los rayos de cada nuevo centro sobre los predecesores son entonces los de $Q$ más individuales. En una fila con masa previa $d$ del grupo y $e$ del exterior, y centro de peso $w$, el cambio de escalera interna se multiplica por $t^e$ por concatenación y por $t^{D_{\rm total}-e-d-w}[w]$ al contar las losas. El producto da el factor global $t^{D_{\rm total}-D_G}$ multiplicado por $t^{D_G-d-w}[w]$, justo el coeficiente local. Esto incluye la corrección a cero de un grupo colineal. La entrada de la primera fila recibe la proyección construida, los cortes garantizan todas las inclusiones y cada maximal tiene el grado requerido. No encontré una hipótesis adicional de rango, tamaño o comparación de pesos.
