# Revisión de Bandas de triples y cuarenta y ocho unitarios

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

Leí dos veces [Bandas de triples](BANDAS_DE_TRIPLES.md). No encontré una brecha bajo las hipótesis de la nota y sus resultados de partida. Se usa la versión corregida del §3.4 de [Rango tres entre los triples](RANGO_TRES_ENTRE_TRIPLES.md).

## Primera lectura

Verifiqué la restricción del presupuesto sobre las rectas distintas de $A$, las cotas de ambos extremos del ancho y los descuentos por dobles exteriores y por los $m$ triples. Tanto el cálculo de $D_0$ como el de $L_*$ conservan la dirección correcta al sustituir las cotas de $\tau$.

En el §3 hay que sumar la pérdida en las ternas ya usadas y la del tablero que queda sobre ellas. La suma da a lo sumo $2K+2+W-3j'$ porque $d'\le c$. El segundo término de (4) asegura suficientes cuadrados. El primero basta para los dominós.

En el §4 las capacidades de las bandas se ponen en orden no creciente. Esto permite tomar la ocupación máxima de la terna en su fila inferior. El salto de altura de una banda puede partir el intervalo libre únicamente en la fila superior de su última terna. En la primera opción de la última línea de (5) el factor del promedio usa $n-b_*=2s-U>0$. En la segunda se añaden al menos $U-\sigma$ plazas mientras no se haya agotado la capacidad total, pues se eligieron primero las ternas de mayor capacidad. La verificación de espacio para los dominós equivale a
$$
                  \Lambda+\sigma\ge W+20z+s'+j' ,
$$
que se sigue de la primera línea de (5) y $\sigma>-M$.

Para el §5 pedí aclarar la pérdida en la última franja de borde cuando $\sigma\le0$. En la versión revisada se cuentan los $\lfloor d/2\rfloor$ cuadrados de las dos filas inferiores que caben a su izquierda. Así $3d-4\lfloor d/2\rfloor\le d+2$. Verifiqué también el intervalo de $D$ obtenido al sumar las contribuciones del rectángulo inferior y de las ternas superiores. La exclusión de la primera terna para el borde superior si $\rho>0$ evita usar una terna que cambia de ancho.

## Cálculo y segunda lectura

Escribí el [control independiente](revision_bandas_de_triples/prueba.cpp) a partir de las fórmulas de la nota antes de leer su programa. Agrupa las elecciones por $u,t,m$ y recorre después $v,b$. En el criterio por el borde se permite la condición más restrictiva de $D_0$ indicada al final del §5. El [registro](revision_bandas_de_triples/prueba.log) se obtiene con

~~~sh
cd revision_bandas_de_triples
c++ -std=c++17 -O3 prueba.cpp -o prueba
./prueba
~~~

Se reproducen los 22 913 796 perfiles, los 32 759 que necesitan más datos, los 650 059 refinamientos y las seis cantidades de la tabla, en su orden. Ningún refinamiento quedó sin salida.

En la segunda lectura contrasté los dos recorridos y las cotas de altura con la geometría de las franjas. Compilé aparte el programa de la nota con las aserciones activas y reproduje su registro sin diferencias.
