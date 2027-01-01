# Revisión de Muchos unitarios y muchos puntos fuera de cada recta

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

Revisé [Exterior sin cota](EXTERIOR_SIN_COTA.md), EC, con los enunciados y argumentos de [Incidencias sin cota](INCIDENCIAS_SIN_COTA.md), IS, y [Edades sin cota](EDADES_SIN_COTA.md), ES. El paso a una sucesión con $\min(u,e)\to\infty$ y a una subsucesión con cantidad fija de descensos es la negación del criterio uniforme para $k$ fijo. Las elecciones de tablero de IS, §1, se hacen antes de exigir divergencia de $D_1(V)/m$. Son legítimas aquí con $m\to\infty$ y $e\to\infty$.

En el ordinario, sumando la desigualdad sobre las parejas de unitarios, se obtiene $F\ge ue/(2(s+1))$ para $u\ge2$. En el de un punto se tiene $F\ge(u-1)e/(s+1)$. De $F=O(m)$ resulta $e=o(m)$. Además cada unitario exterior a la recta $A$ tiene al menos $m-e$ rectas por él, una por cada punto de $A$. Por tanto $F\ge u_Q(m-e-1)$, con $u_Q$ la cantidad de esos unitarios. Se sigue que $u_Q=O(1)$ y que la cantidad de centros unitarios diverge. Sugerí esta simplificación al autor.

Comprobé las dimensiones de los dos tableros. En el ordinario, el corte de $A$ deja $K$ columnas y cada corte restante las recorta sin afectar el rectángulo inferior. La diferencia de grado $i<W$ se obtiene de las diagonales porque $i\le r-s+1$ y $a_x\le s$. Al sumar $T_A$ y la corrección de ES, (3), se cancela el aporte de los pesos de $A$ y queda exactamente $\sum_{x\in Q}(a_x-j-1)_+-K$. El error de las restantes rectas de exceso positivo es de orden a lo sumo $K$, pues sus masas se acotan por $s+2$ veces sus excesos. En el tablero de un punto el rectángulo inferior se obtiene al final de la ordenación de rayos y se tiene $q=V$.

## 2. Segunda lectura

El límite de $q_j/K$ puede fijarse simultáneamente en el intervalo real extendido para los índices finitos. Por (1), las coordenadas con límite infinito son las de un prefijo. Si el número de centros unitarios es $u_A$, por ejemplo basta tomar $L$ como la parte entera de la raíz cuadrada del mínimo de $m/K,u_A$ y los $q_j/K$ con $j<d$. Hay $O(K)$ centros en las dos primeras reglas de retención y $O(M)$ en las otras. La elección de $M$ rectángulos por índice preserva sus aportes, pues un término que no necesita retener centro es un término puramente exterior. Al restringir una recta buena que pierde su centro queda exactamente este último término, admitiendo cero.

En los perfiles retirados se puede reducir el soporte de la combinación real no negativa a lo sumo a $s$ vectores. Una dependencia no trivial tiene ambos signos porque las áreas son positivas. El redondeo afecta a la altura total en $O(1)$ y a las frecuencias en $O(K)$. Cada banda de copias idénticas realiza las cuentas antes de marcar arriba porque las alineaciones horizontales y verticales hacen que una marca de otro rectángulo no quede más cerca. Marcar la fila superior impide cualquier interferencia desde arriba y solo puede afectar a una vecindad de espesor acotado. Los índices a partir de $d$ se conservan exactamente.

En el conjunto reducido de bloques, cada bloque no bueno distinto del de centros tiene a lo sumo un centro, por lo cual el número de parejas centro-exterior no buenas es $O(K)$. Los $v$ centros unitarios retenidos, con $v/L\to\infty$, dan $ve-O(K)$ parejas buenas de ese tipo, de modo que $D_1(V')/M\to\infty$. El argumento de IS, §2, para los otros $D_j$ usa solo la partición de las parejas, el número de puntos comparable con $M$, el tamaño acotado de las buenas y las $O(M)$ incidencias en las demás, propiedades que se mantienen.

Para $d'\le j<d$ la cuenta $V'_j=O(M)$ permite $O(1)$ exteriores y $O(L)$ centros de peso al menos $j+2$. Al acotar los aumentos de la frecuencia por las parejas de esos puntos en buenas se obtiene $O(L)$, pues no se cuenta ninguna pareja de centros. La transferencia a $q'$ cuesta $O(K)$ y $K+L=o(M)$. Desde $d$ las cuentas originales son $O(K)=o(m)$. La cota por parejas de IS, §3, da en el ordinario $O(1)$ pesados, y a lo sumo uno si $q_j=o(K)$. En el tablero de un punto se puede usar la cota individual. Las cuentas acotadas siguen gozando de convexidad porque se conservaron idénticas en esos índices. En consecuencia los grupos de frecuencias de orden $M$, de orden a lo sumo $K$ y de tamaño acotado se resuelven por IS, §4. Las condiciones para la franja de cuadrados y para el prefijo restante son las de IS, §5. Si el prefijo tiene longitud uno basta marcar lo que queda. La segunda lectura no deja objeciones.

## 3. Control independiente

Antes de consultar el código del autor escribí el [programa](revision_exterior_sin_cota/prueba.py). Desde su carpeta y con las aserciones activas se reproduce el [registro](revision_exterior_sin_cota/prueba.log).

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~

Se usan 32 geometrías con $e=10,12,16,24$, $a=2,3,4,5$ y dos variantes. En una recta hay $e^2$ centros de peso $a$ y $e$ unitarios. Fuera hay $e$ dobles. Se asignan $3e$ parejas distintas de exteriores a otros tantos centros de peso $a$ para formar ternas y se completan las parejas restantes. En una variante se agrega a la recta un punto de peso $s+1$ con $s=a+3$ y se usa su tablero. Se comprueban las cuentas obtenidas del numerador, el área y la extracción de bandas. Para $d=a+1$, las dos cuentas finales son $4e,e$ en el ordinario y $6e,3e$ en el de un punto. Se mantienen exactamente en el resto. En las bandas se calcularon las distancias de 520 800 celdas en total.

Para contrastar la reducción de perfiles por combinaciones reales se ensayan también 200 listas sintéticas de perfiles con ancho fijo por lista y particiones en partes $b$ y $2b$. Se reemplaza cada combinación por los dos extremos por interpolación racional según el número de partes grandes. En 171 listas los coeficientes nuevos no son enteros. Se comprobaron la conservación de área antes de redondear, las distancias tras redondear y marcar las filas superiores y una cota lineal del error. Los controles son auxiliares. No se intenta verificar por muestreo el argumento asintótico.

La simplificación sobre los centros unitarios se incorporó en la versión revisada. Reproduje también el registro del autor, incluidas sus 154 pilas y las 186 expansiones.
