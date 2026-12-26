# Revisión independiente de la cara completa

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen.** No encontré un error en [CARA_COMPLETA](CARA_COMPLETA.md). La construcción cubre todos los tamaños con asistencia de cómputo. Verifiqué el tramo finito con programas propios, sin importar ni ejecutar las funciones de los autores. Es una revisión de la misma familia de modelos. La conclusión se refiere a la cara de un espacio simple con pesos unitarios. La conjetura de Stanley con pesos arbitrarios sigue abierta.

## 1. Pruebas de base y condiciones suficientes

Leí [BANDAS, §§1 a 3](BANDAS.md), [CARA_RESERVADA](CARA_RESERVADA.md), [PISOS_CARA](PISOS_CARA.md), [D′, §§1 a 4](../../continuacion-2026-11-27/informe.md) y la [pila virtual con espesores, §1](../../avances-2026-11-28/estrategia/PROPUESTA.md).

Con dos rectas largas, sea $q=v-K\ge2$. Ante la falla de (C), las rectas que cruzan la mayor dan
$$
1+Kq-\binom q2\le L<v+(q-1)/2+\binom q2.
$$
Se obtiene $K<q+3/2$. La suma de los cuadrados de sus tamaños exteriores es a lo sumo $q(v-1)$. Así $K^2q\le(L-1)(v-1)$. Junto con $L<3v-8$ y $2q\ge v-1$, da $K^2<6v$. Ninguna de estas cuentas usa el umbral 1024.

Para el tramo grande comprobé la cota espectral de PISOS_CARA. En el núcleo de la traspuesta de la matriz de las rectas largas, la forma cuadrática de $D$ sobre un vector unitario es al menos $q$. La suma de cuadrados de las entradas de $D$ es $(K-1)^2\sum e_x+\sum e_x^2$. La cota $\sum e_x\le i(i-1)(L-t)$ da (1) de esa nota. Los pasos $K^2<6v$, $q>0{,}92v$, $K<1{,}81\sqrt v$ y $q>0{,}94v$ valen desde 1024. El factor de $i(i-1)$ es menor que 15. Al quitar una recta mayor se conservan las cotas (2) por integridad. También comprobé las dos comparaciones de (4) con las filas disponibles.

Para el tramo finito, recalculé el balance de cada piso grueso con $h$ doses y $W-2h$ unos. Con signo opuesto al del numerador, cada parte $w$ suma uno en masa $w+r$ y resta uno en masa $w$. Se restan además $W-h-1$ en masa $r$. Así la suma para masas mayores que $i\ge2$ da la tabla de la §2 de CARA_COMPLETA, también para $r=3$. Su suma ponderada es
$$
\sum_{i=2}^{r-1}i+r(W-h)+(r+1)h
=rW+\binom r2+h-1.
$$
El tablero pierde $rW+\binom r2$. La diferencia es $h-1$ incluso con muchos unos. Los huecos entre cortes consecutivos miden a lo sumo dos al incluir los extremos. Por eso cada corte nuevo tiene un corte viejo en la ventana indicada.

En D′ se permite demanda cero al final. El Lema 2 sigue dando al menos $p+1$ filas al comenzar cada ronda positiva. Con $J=k$ solo podría quedar una fila de largo $k$ en un fallo. Dos obligarían a tener al menos $k+1-z>p$ filas libres, donde $z\le J-p$ cuenta las reservas. Así se conserva la identidad del área con largos libres distintos.

Para un nivel $i\ge2$ con resto positivo, las rondas previas de ese nivel fueron regulares. Cada oferta menor que $k$ redujo en uno la diferencia con el nivel anterior. Desde la primera de esas rondas hay a lo sumo $k+i-1$ filas. Si se contaron $c$ rondas, hacen falta $(c+1)(i+1)$ filas, incluida la ronda actual por el Lema 2. Así (T) da la diferencia estricta para los índices tocados. Para los demás, $B=B_{i+1}=1$ implica $R_i\le J\le k$. Con $B\ge2$ el exceso $1+\sum r$ se compensa con $iB$. La cota del Lema 3 de D′ vuelve a dar $c<B\le t_i$. Esto basta para la Proposición 4, sin exigir que los $t_i$ decrezcan. La cuenta de tamaños de los ladrillos y la serie truncada usan solo los $t_i$ con $i\ge2$.

## 2. De 18 a 1023 por intervalos calculados directamente

Usé enteros de 64 bits en C++. En lugar de fijar un intervalo y preguntar si cierta cantidad de incidencias es posible, calculé directamente umbrales para $L$.

Para todo entero $x$ y $d\ge1$ vale
$$
x(x-1)\ge 2dx-d(d+1)
$$
porque $(x-d)(x-d-1)\ge0$. Escribo $P(x)=x(x-1)$.

**Piso para $L$.** Quedan $L-2$ secundarias después de excluir también una de tamaño $J+2$. Sus tamaños menos uno tienen suma al menos $X=Kq-J-1$ y suma de $P$ a lo sumo $Q=P(q)-P(J+1)$. Por tanto
$$
L\ge 2+\left\lceil\frac{2dX-Q}{d(d+1)}\right\rceil.
$$
Usé $d=1+\lfloor Q/X\rfloor$. Tomé el máximo con $v$, $2+(K-1)(J+1)$ y las dos cotas de capacidad por cruces y por pares ordenados de la §3. En el primer barrido recorrí $3\le K\le v-2$ sujeto a $K^2q\le(3v-10)(v-1)$. Acoté $J$ directamente por $K-2$ y $q-1$. El techo de $L$ viene de la falla de (C) y de $L\le3v-9$.

**Techo para certificar $B_i\ge b+1$.** Si $0\le b<v-1$ y $B_i\le b$, tomo la mayor y $b$ secundarias que incluyan todas las de tamaño $>i$. Los grados de los puntos entre esas rectas cumplen $\sum P(d_p)\le b(b+1)$. El total de incidencias de las $b$ secundarias queda acotado por
$$
E=\min\left(b(J+2),\left\lfloor\frac{b(b+1)+vd(d+1)}{2d}\right\rfloor-K\right).
$$
Usé el menor $d\ge1$ con $vd(d+1)\ge b(b+1)$. Si $s=L-1-b$, los cruces piden $s(i-1)\ge Kq-E+b$. Los pares ordenados piden $sP(i)\ge P(v)-P(K)-E(J+1)$. Por tanto la hipótesis es imposible para todo
$$
L\le b+\max\left(
\left\lceil\frac{Kq-E+b}{i-1}\right\rceil,
\left\lceil\frac{P(v)-P(K)-E(J+1)}{P(i)}\right\rceil
\right).
$$
El extremo está incluido por la unidad de diferencia entre $L$ y $s+b$. Con $b<0$ la petición es automática. Para $b\ge v-1$ no certifico nada.

Para cada elección de pisos, el menor de los techos prueba todas las condiciones (T). La condición (M) mejora con $L$. La evalué por diferencia de área y demanda, usando el numerador para los aportes. El barrido toma el primer entero pendiente, busca pisos y avanza hasta una unidad después del techo certificado.

Pasaron las cotas necesarias 147.166 ternas $(v,K,J)$ con 36.020.477 valores de $(v,K,J,L)$. Pueden incluir datos no realizables. El primer barrido no dejó enteros sin cubrir. El segundo usó la partición de CARA_COMPLETA para contrastar los conteos.

| Espesores | Intervalos propios | Enteros cubiertos | Intervalos con la partición del borrador |
|---|---:|---:|---:|
| $(2)$ | 104.542 | 16.507.852 | 147.325 |
| $(2,3)$ | 32 | 50 | 39 |
| $(2,4)$ | 42.879 | 19.512.575 | 1.950.133 |
| Sin cubrir | 0 | 0 | 0 |

## 3. Hasta 17

Con Python enumeré las multiplicidades admisibles de cada tamaño tras distinguir una recta mayor. Incluí los casos sin rectas largas. Respeté los presupuestos de pares totales y exteriores y la intersección de las dos mayores. Los 24.505 perfiles para $4\le v\le17$ coinciden con [REVISION_BANDAS, §3.3](REVISION_BANDAS.md). De ellos, 482 tienen al menos dos rectas largas y fallan (C). Hay exactamente una máscara por cada uno en [caras_17.txt](segmentos/caras_17.txt). El caso $v=3$ cae en el Lema F.

Trasladé los maximales indicados una unidad en $z$. Agregué los de la cara y construí el ideal completo por unión de cajas. Comprobé todos los divisores inmediatos y que sus maximales fueran exactamente los indicados. Para la serie usé los independientes del dual. Si $A$ es la lista de tamaños largos, el número de independientes de tamaño $j\le v-3$ es
$$
f_j=\binom vj-\sum_{s\in A}\binom{s}{v-j}.
$$
En efecto, el complemento tiene al menos tres puntos y no genera si cabe en una recta única. Comparé el histograma con los coeficientes de $\sum_j f_j y^j(1-y)^{v-3-j}$. Los 482 ideales pasan, con 218.058 monomios en total. Como control negativo, cambiar de 0 a 1 el primer bit de la máscara de seis puntos provoca el rechazo esperado.

## 4. Reproducción

Desde la carpeta de los verificadores, con la ruta del archivo de máscaras como argumento, se ejecutan estos comandos. El segundo modo de C++ solo sirve para contrastar la tabla del borrador.

```
python3 menores.py ../segmentos/caras_17.txt
c++ -std=c++17 -O2 intermedios.cpp -o intermedios
./intermedios
./intermedios particion
```

Ambos programas exigen comprobaciones activas. Tienen topes de 15 y 45 segundos respectivamente. El control no necesita un optimizador.

Los [programas y registros](revision_cara/) se guardan con la nota.
