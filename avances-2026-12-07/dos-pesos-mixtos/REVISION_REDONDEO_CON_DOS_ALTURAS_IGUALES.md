# Revisión de Redondeo con dos alturas iguales no enteras

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Instancia distinta de la autora. Ningún humano revisó este texto.

Revisé [la nota](REDONDEO_CON_DOS_ALTURAS_IGUALES.md) con las hipótesis de [Partes consecutivas](PARTES_CONSECUTIVAS.md), en particular la exclusión de relaciones cortas, el rango indicado allí y la partición de un solo peso. No encontré una brecha en la prueba candidata a mano.

## 1. Primera lectura

Los dos nacimientos en $j$ acotan $n_*$ por dos. Cada destino de un positivo con dos pasos de $j$ ya consume dos de las $M$ copias. Así $M=n_*=2$ y los dos destinos deben ser distintos. Los signos posteriores salen de la no negatividad de los $U_{jk}$.

Al sustituir $I=J+R-P$, los huecos de cada tramo en $j$ suman una forma de coeficiente uno en $J$. En un tramo neutro, el único hueco que contiene $I$ consume todos los coeficientes posteriores a $j$ disponibles. Los huecos de los positivos contienen su destino posterior, por lo que no pueden acompañarlo. En los dos tramos restantes los segundos huecos tienen que distribuirse uno en cada uno, pues su destino ya aparece en su propio primer hueco. Esto da las dos parejas del §3. El paso de $j$ en un neutro que contiene $I$ exige inmediatamente el paso de $i$. Ningún paso de índice menor podría preceder a éste manteniendo un hueco que contuviera $I$.

Una duración que acaba en $i$ no alcanza $j$ y no puede terminar en $x$. Su hueco en $i$ es su edad. En la fusión se compara la lista de huecos con los $Q$ y esas edades. Cada fusión estricta eleva la suma de cuadrados, aun después de fusiones anteriores. Esto justifica la supervivencia de las esquinas sin suponerla de antemano.

Para $k<l$ en $R$, la cuenta $U_{kl}=N_+(k)$ se obtiene de la suma de huecos porque $l$ es posterior y $\rho_l=-1$. Si $k$ perteneciera a $A\cup B$ antes de algún $l$ de $D$, habría ya $1+N_+(k)$ pasos que contribuyen, imposible. Dos etiquetas de $D$ necesariamente se usan en orden decreciente entre los dos pasos de $j$. Cada destino de los positivos aporta en todos los pasos de su camino. Las cuatro copias de $u,v$ quedan agotadas en la fila de cada $k\in D$. Esto verifica las entradas de la tabla de los dos funcionales del §5.

## 2. Control y segunda lectura

Escribí y ejecuté [prueba.py](revision_redondeo_con_dos_alturas_iguales/prueba.py) antes de ver el programa de la autora. El [registro](revision_redondeo_con_dos_alturas_iguales/prueba.log) incluye 486990 asignaciones de clases y cantidades de fuentes positivas para conjuntos de dos a seis etiquetas, ensayando solo los filtros de incidencias del §4. También se revisan las dos orientaciones de los tramos del §5 y 63 comparaciones de numeradores por inclusión y exclusión. Para estas últimas usé el ejemplo de Dos semienteros con tres bases de perturbación y una escala de veinte para ensayar ambos desplazamientos desde cero hasta un medio. Las bases pequeñas solo dan ejemplos numéricos. Después consulté el programa de la autora y reproduje el registro con Python 3.12.16.

En la segunda lectura comprobé la necesidad de una separadora en el segundo caso del §5. Las dos coordenadas restadas llevan $b_k$ una vez cada una y la masa previa solo una vez. Si no hubiera una esquina anterior que aportara ese coeficiente en su edad, la suma de huecos lo llevaría con signo negativo. No lo puede llevar porque el coeficiente de $b_k$ en $I$ es positivo. De ese modo la suma de valores de los funcionales en el tramo elegido selecciona exactamente el hueco no entero que debe seguir el cambio de altura de la negativa de la izquierda.

El §6 conserva todos los extremos al insertar el espesor $2t$. Se llega al límite por inclusión y exclusión, una suma finita y continua para potencias de base positiva. En el límite un sitio con coordenada cero o una coincidencia reduciría el coeficiente principal en valor absoluto. Se conserva por tanto el número de sitios positivos distintos. Esta conclusión se limita a las hipótesis iniciales.
