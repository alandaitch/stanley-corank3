# Revisión de Triples de rango tres con masa hasta cuarenta y siete

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

Revisé [Triples de rango tres con masa hasta cuarenta y siete](TRIPLES_DE_RANGO_TRES_HASTA_43.md), en adelante TR. Antes de consultar el programa de TR escribí el [control independiente](revision_triples_de_rango_tres_hasta_43/prueba.cpp). Usé la [tabla de maximales](maximales_triples_de_rango_tres_hasta_43.txt) como dato.

### Parámetros y desigualdades

Con $M\ge11$ y $b+t\le u+2-\ell$ sale $u\ge5$. También $3b+4t\le n+2$ y $W=M+b+2t-4\ge13$. Los tres lados del triángulo de triples son distintos y los tres dan cortes de tamaño al menos dos. Los seis puntos exteriores de cada recta incluyen un triple, así que $W-B\ge8$. La condición $i+j<u+b$ sobre las rectas viene de descartar un exterior con todos los pesos tres. Por [Cinco a ocho impares](CINCO_A_OCHO_IMPARES.md) podemos exigir $u+t\ge9$.

Las cotas de $\tau$ siguen de [Rango tres entre los triples](RANGO_TRES_ENTRE_TRIPLES.md), §2, conservando $\ell$ en la suma de cortes. La mejora por $B+B_2$ usa que dos rectas con triples se cortan en a lo sumo uno, por lo que la suma de las dos contribuciones a $\sum(h'-1)_+$ no excede $t-1$. La cota inferior de $D$ vale por (7) de [Tres pesos y dos caídas](TRES_PESOS_DOS_CAIDAS.md) antes del último paso, pues el coeficiente de $\tau$ en ella es $2m-1>0$. Para $m=2$ la comparación $(t-2)u-2\ge\binom{t-1}2$ sale directamente de $u\ge5$ para $3\le t\le6$ y de $u\ge t-2$ para $t\ge7$. Para $m\ge3$ la cota $D\ge(t-m)u+(m-2)\tau-2$ implica $D>\tau$. Esto permite exigir $J\ge0$.

Verifiqué (4) por el rango de la matriz de incidencia sobre los puntos impares, pues su restricción a las rectas que tienen al menos dos de esos puntos da producto por la traspuesta con diagonal estrictamente positiva al descontar la matriz de unos. Las tres cotas en el mínimo $G$ solo usan las direcciones de los puntos unitarios, la masa máxima y el presupuesto de cortes. Para (5), cuando $h'\ge2$ la diferencia entre el cobro mínimo $(2j+3h'-4)(2j+3h')$ y $5jh'+12\binom{h'}2$ vale
$$
       4j^2+(7h'-8)j+3h'(h'-2)\ge0.
$$
Con un triple y $j\ge1$ la diferencia mínima es $(j-1)(4j+3)$. Las parejas de dos triples o de triple y doble siempre se producen en cortes positivos.

### Franjas

Toda etiqueta uno ve una marca dentro de la franja. Una etiqueta dos ve un uno interior y ninguna marca en un paso, aunque se marquen todas las celdas de las franjas vecinas. Así las asignaciones verificadas se pueden sumar. Al recorrer las filas de arriba abajo cada sucesora vertical ya está fijada, y los valores a la derecha se conocen dentro de la fila propuesta. El eventual vecino exterior solo exige prohibir el dos en el extremo derecho de la fila. La altura adicional usada por TR sirve también cuando el primer ancho es menor que seis.

Los estados del control usan las mismas etiquetas de frontera, codificadas en base tres, y un intervalo de cantidades de unos para cada cantidad de doses. El descarte de un intervalo separado del retenido reduce a lo sumo el conjunto de certificados. El control conserva los intervalos por orden de código y combina las franjas en el orden de TR. Guarda series para las franjas ya vistas, estados parciales por altura y resultados de emparejar franjas con un prefijo común de alturas.

## 2. Comprobación independiente

Para cada $W,B,\ell$ se generan las opciones $u,b,t,m$ antes de considerar los demás cortes. Luego se completan las cotas con los datos de la lista. Para verificar la capacidad de parejas de triples contamos, para cada $r$ entre uno y $m$, los cortes con $c+4\ge3r$ y multiplicamos su cantidad por $r-1$. Sumando se obtiene exactamente la cota del §3 sobre esa capacidad.

En cada lista con opciones se calcula para cada $D$ el intervalo de $J$ de las seis cotas menos restrictivas. Se le resta el intervalo obtenido por franjas. Se exige que cada par conservado cumpla las seis cotas de al menos una misma opción.

En el filtro de parejas del §5 se recurre por cortes y se eliminan las tres cantidades $P,a,d$ de masa hasta cuatro como sigue. Sean
$$
 d_0=D-k+\ell+1-Y-G',\qquad
 a_0=t(M-2)-\ell-\sum_{\rm cortes} h'(i+j+h'-2)-Z-2D+J.
$$
Por (6) se tiene $d=d_0-P$ y $a=a_0+2P$. Al sustituir en $P+3a+6d$ se obtiene $P+3a_0+6d_0$. Queda por tanto la prueba exacta
$$
      \max(0,\lceil-a_0/2\rceil)
        \le\min(d_0,\lfloor Z/2\rfloor,X-3a_0-6d_0).
$$
El control exige el máximo de triples $m$ y el agotamiento de los saldos $V,A$. Con esta prueba terminal se comprueba si queda algún reparto de los saldos. La existencia de una matroide con ese reparto no se exige.

Se ensayan las 30 rondas directamente sobre los cortes originales de cada lista pendiente. Contamos las celdas de cada diagonal hasta obtener los $W$ primeros coeficientes del vector y agregamos $H-D,H-D-J$. Para cada vector de la tabla leemos los maximales del grado prescrito sin repeticiones y dividimos por todas las variables posibles en cada grado sucesivo, eliminando los divisores repetidos. El conjunto de vectores de la tabla debe coincidir con los pedidos en ambas direcciones.

| Etapa | Recuento |
|---|---:|
| Listas con opciones | 2 047 910 |
| Pares de las cotas agregadas | 76 996 313 270 |
| Pares conservados al final del §4 | 18 627 |
| Vectores del §5 | 1 624 |
| Vectores tras 30 rondas | 340 |
| Coeficientes de la tabla | 7 274 |

El [registro](revision_triples_de_rango_tres_hasta_43/prueba.log) se reproduce desde su carpeta de esta forma, con las aserciones activas.

~~~sh
c++ -std=c++17 -O3 prueba.cpp -o prueba
./prueba ../maximales_triples_de_rango_tres_hasta_43.txt | diff - prueba.log
~~~

## 3. Segunda lectura

Repetí la lectura de las cotas y de las transiciones de TR. Contrasté ambos programas. En la verificación de parejas el autor puede ensayar todos los pares pendientes de una lista para una opción que admite alguno de ellos. El control independiente solo ensaya los compatibles con esa opción. Ambas pruebas retienen todo caso necesario. Las cuentas coincidieron para las 31 filas por $W$ y las 30 rondas del §6. También reproduje el registro de TR. Las dos vueltas no dejaron observaciones pendientes.
