# Revisión de Centros colineales con rayos de hasta cinco

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

Revisé dos veces [Rayos de hasta cinco](RAYOS_DE_HASTA_CINCO.md). Confirmo su versión con $h\le4$, o $h=5$ y $m\ge22$, y la condición cúbica para cualquier $h\ge3$, bajo los supuestos del §1. No hay prueba general.

## Pegado y parte a mano

* En el §2 las alturas para $x\ge n$ son cero en cada $E_i$ aunque $g>0$. El rectángulo de base añadido llega solo a $x=n-1$, que es el último lugar de la última parte ordinaria. En el extremo de cualquier parte no vacía el máximo local suma $(e_i-1)+(m-e_i+D-s_i-1)+(s_i-1)=m+D-3$. El sumando de los rectángulos de base es $[n]\sum_i t^{s_{i-1}}[a_i][D-s_i]=[n]H_2(T)$, separando por primer centro usado. En esos generadores los $g$ unitarios comunes son de elección libre, cada uno con factor $t+(1-t)=1$. Los demás términos coinciden por el número de centros elegidos, incluso si $Q$ no tiene rango tres.
* Los saltos en (1) de la nota son suficientes por resta de alturas en dos pisos consecutivos. El orden dado los garantiza también cuando empatan los máximos. La parte común, situada al final, no exige (R) de [Capas de rayos](CAPAS_RAYOS.md) porque su principio es $n\ge k$.
* En §§3–4 verifiqué (2) por recuento de parejas y la disminución de los parámetros de (M) tras un recorte. Incluso si la mayor recta es la parte común, su tamaño disminuye a lo sumo lo que disminuyen los rayos ordinarios que todavía miden al menos tres. El argumento para $4k\le m$ permanece válido. Para $4k>m$ el umbral da $m-b-1\ge(8b+1)b(b+1)$, suficiente para el promedio indicado.

## Verificación independiente

Escribí el [control independiente](revision_rayos_de_hasta_cinco/prueba.py) antes de leer el programa de la nota. La primera lectura encontró que extender el mismo barrido sin restricciones a $h=5$, $11\le m\le21$ dejaba casos sin resolver por esas desigualdades, entre ellos $m=11,L=5,H=3,V=(5)$. La versión final excluye ese intervalo para $h=5$.

Mi filtro inicial sigue otra vía. Sea $A_j$ la suma de las parejas perdidas por los rayos al recortar $j$ capas, **incluida la parte común**. Se conservan los doses en la lista a efectos de contar parejas. Las secundarias recortadas suman al menos $N_0-A_j$ parejas porque el nuevo máximo no excede $L$. La segunda longitud no supera $H$. Si falla (R) en $j<b$, con $i=b-j$ la suma correspondiente de excesos de las secundarias recortadas es a lo sumo $k-1$, por monotonía. Por (2) aplicado a esa lista,
$$
 B+A_{j+1}\ge\left\lceil\frac{2N_0-(H+i)(k-1)}{i(i+1)}\right\rceil
                  +h-j-1 .
$$
En efecto $i(i+1)\ge2$ y $A_{j+1}-A_j\ge h-j-1$ por el primer rayo ordinario. Se toma el máximo con la primera cota de (2) sumando a esta el ahorro de ese rayo tras $j+1$ recortes. Si el resultado garantiza (M) para $j+1$ en cada paso, la prueba termina por inducción desde $j=0$ y la validez automática de (R) para $j=b$.

Para los casos restantes generé las listas empezando por las extensiones más pequeñas. Usé la misma inducción con $i$ y el prefijo exactos de cada fallo posible y el ahorro de todos los rayos ordinarios. La contribución de la parte común a $A_{j+1}-2A_j/(i(i+1))$ es no negativa. Además verifiqué para cada una de estas listas el procedimiento (5) del texto sin los atajos del último párrafo del §5. En (5) se controla la pérdida al quitar la contribución máxima porque esta tampoco aumenta. Si el margen falla en una etapa se continúa a la siguiente.

| $h$ | Ternas | Con detalle por mi filtro | Listas | Requieren (5) tras la inducción |
|---:|---:|---:|---:|---:|
| 3 | 301 | 0 | 0 | 0 |
| 4 | 76 275 | 6 | 41 | 0 |
| 5 | 1 978 714 | 113 | 5392 | 5 |

Desde la carpeta de la nota con Python 3 y las aserciones activas se reproduce el [registro](revision_rayos_de_hasta_cinco/prueba.log).

~~~sh
python3 -B revision_rayos_de_hasta_cinco/prueba.py | diff - revision_rayos_de_hasta_cinco/prueba.log
~~~

La segunda lectura incluyó el programa original, sus atajos por conteo de rayos y su ejecución completa. Reproduje el registro sin diferencias. Los recuentos intermedios distintos se deben a los filtros de entrada al detalle. Sin objeciones en el alcance final.
