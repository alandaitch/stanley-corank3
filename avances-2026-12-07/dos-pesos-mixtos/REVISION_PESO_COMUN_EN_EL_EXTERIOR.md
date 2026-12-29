# Revisión de Dos caídas con un peso común en el exterior de una recta

29 de diciembre de 2026. Segunda instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

Revisé dos veces el [argumento](PESO_COMUN_EN_EL_EXTERIOR.md) y escribí un
[verificador independiente](revision_peso_comun_en_el_exterior/prueba.py)
antes de leer el programa en C++. No encontré una brecha.

## 1. Reducciones y fórmulas

Usé como insumos las pruebas citadas de los casos anteriores. Para los dos
centros iniciales comprobé que Tres colas, incluidas las salidas por Dos colas
y Torres por corridas, usa las dos paredes de Cubo. El pegado permite las
esquinas defectuosas porque se requiere el límite de grado y la inclusión sobre
la arista común. Si se permutan los dos ejes privados de las paredes, se mantiene
esa inclusión. En el paso de inserción, al buscar un corte desde
$X+1-v$ hasta $s-1-Z$ hay al menos $a+1$ enteros seguidos y ambos extremos
quedan entre uno y $s-1$ cuando $X\ge v$. Ningún hueco de la composición
admite tantos enteros consecutivos sin un corte. La traslación preserva
los maximales y cada maximal del piso nuevo se prolonga hasta la última copia.
Cuando solo dos centros tienen un grupo que rebasa el umbral, esos centros
pueden elegirse primero. Por eso en el caso que queda hay tres centros
distintos y la cuenta de intersecciones de (1) vale incluso si la recta
máxima es una de sus rectas.

En la notación de la prueba, descontado el término de los triples, los aportes
locales a $F_0$ son $l,l+1,l,0$ en orden $q=0,1,2,3$. Los de $\Lambda$
son $\min(l-1,2),\min(l,2),1,0$. Así $F_0=2\Lambda+y_0$ se puede
comprobar por recta. Los términos de $F,D$ que dependen de $p$ se cancelan
al retirar las franjas, salvo una contribución $s$ cuando $b+g=0$.
Para la primera cota de (3) la desigualdad local equivalente es
$$
  3F_{0,L}\ge l(l-1)+2l[1\le q\le2]-c^2-4c+q c[q\ge2].
$$
Se obtiene sustituyendo $l=c+4-q$ si $c>0$ y comprobando directamente
los casos menores. La segunda cota se comprueba con la misma sustitución.
Al acotar ambas basta conocer $C_2+C_3$ y $C_3$ por abajo, tal como se
hace en el §5. No es necesario deducir una cota separada $C_2\ge c_d$.

## 2. Piezas y cotas

Para $y\le0$ los cuadrados alineados se eligen en un ideal de índices.
El complemento conserva los sucesores que estén en el tablero, como pide
la cobertura por tres colores. Para $y>0$ la
franja interior de ancho $v$ aporta $(D,R)=(v-1,1)$.
La de borde aporta $(v,0)$ y la última columna carece de sucesora
horizontal. Los cuadrados no tienen que estar alineados después de las
franjas porque ahora se marca cada celda suelta. Las dos sucesoras de
cada celda de edad dos siguen sin marcar, salvo sucesoras inexistentes.
Los gastos de margen en (6) son tres por cada cambio de altura de una
franja, más dos por cada franja interior. En el caso $b+g=0$ el último
corte de tamaño $e\ge4$ garantiza altura seis a su izquierda, los otros
dos grandes dan la cota del ancho y $R\ge2$ permite las dos franjas.

Para $b+g\ge11$ el peor reparto en la cota del §4 es $b=11,g=0$.
Ya da $2s+2$ para $s=9$ y aumenta más rápido que $2s$.
Para $s\ge25$ y $k\ge19$ la desigualdad de $6\Gamma$ sale de
$S\le(K-1)C$ y $C\le s$. En $k\le18$, a cada recta distinta de la
máxima le corresponde a lo sumo $l-1$ parejas transversales. El mínimo
para $s=25$ de la parábola en $5\le k\le18$ es $173/3$ y en
$7\le k\le18$ es $62$. Son suficientes para ambos márgenes.

## 3. Control propio

El programa genera particiones crecientes de suma a lo sumo $s$.
Solo omite por adelantado $b=0$ si $s<12$, ya imposible por (1).
Construye las alturas por sustracciones columna a columna en el triángulo.
Para $y>0$ calcula una máscara de todos los $R$ cubiertos con cada
elección de franjas y de número de dominós. Si caben $Q$ cuadrados, se
cubren exactamente los $R=m+t,\ldots,m+t+Q$ con esa elección y esos
pares de columnas. La unión de máscaras debe contener
$$
  1+\epsilon\le R\le
  \min\big(D_{\max}-y,\lfloor (2B-F_{\min}-5y)/8\rfloor\big).
$$

Para el dominó considero la pérdida de capacidad en lugar de volver a
contar los cuadrados para cada columna. Al recortar dos celdas superiores
de una columna en la que cabe el dominó, el par pierde cero o un cuadrado.
Si disponía de $a$ y su base común estaba en $d$, no pierde ninguno
cuando $a=0$ o la columna recortada conserva altura al menos $d+2a$.
Una columna sin pareja no causa pérdidas. Se toma la menor pérdida posible.

El [registro](revision_peso_comun_en_el_exterior/prueba.log) confirma
1 262 372 perfiles, 1 234 987 por (6) y 27 385 por el detalle de (4) y
las piezas. Hubo 341 267 valores positivos de $y$ con intervalo no vacío
y 10 551 114 parejas $(D,y)$ en esos intervalos. Todas quedan cubiertas.
Reproduje también el registro del programa en C++17 tras leerlo.
Para repetir el control propio, ejecutar dentro de la carpeta de la revisión

~~~sh
python3 prueba.py | diff - prueba.log
~~~

La comprobación depende del supuesto $h_{r-2}\ge h_{r-3}$ y del peso
común en el exterior. No se ha verificado aquí el caso general.
