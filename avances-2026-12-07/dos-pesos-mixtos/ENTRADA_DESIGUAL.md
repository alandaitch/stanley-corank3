# Entrada en tres pesos con paridades distintas

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Lema

Usamos los pesos $\alpha\ge\beta\ge\gamma$, clases $A,B,C$ y frecuencias de [Paridad inferior](PARIDAD_INFERIOR.md), pero ahora $b,c$ tienen paridad opuesta. Suponemos $Z=\#ABC>0$. Fijamos $1\le s\le\min(b,c)$ y ponemos
$$
 p=b-s,\qquad q=c-s,\qquad t=\min(s,2),\qquad L=[BB],\quad S=[CC],\quad X=[BC].
$$
En la última fila de $B$ tenemos $k$ mixtas según [Dos primeras, §1](DOS_PRIMERAS.md). La primera de $A$ debe tener $s$ mixtas, todas las parejas puras posibles y la única suelta. Se permite abrir las parejas puras que se quiera.

**Lema.** Podemos exigir en esa primera fila una de las subpalabras siguientes, conservando las cuentas de $B$ y el empalme desde $C$.

- Si $p$ es par, pedimos $L X^t C S$. Omitimos $L$ si $p=0$ y $S$ si $q=1$.
- Si $p$ es impar, pedimos $B X^t S$, omitiendo $S$ si $q=0$. Si $p\ge3$ podemos pedir, como alternativa, $X^t S$ con la misma convención, y en algún lugar tres $B$ consecutivas que incluyen la suelta y una pareja. Esta alternativa permite que las tres estén separadas de $X^t$.

La separación de las dos peticiones para $p$ impar responde a una limitación de las palabras inferiores que empleamos. Por ejemplo, en $B$ con índices módulo cinco, tomemos las ternas $C_i B_{i-j} B_{i+j}$ para $0\le i\le3$, $j=1,2$. Añadimos $A_{i\bmod 2} B_i C_i$ para esos cuatro índices. No se repiten pares. Se obtiene un matroide simple de rango tres declarando bases las ternas restantes. Hay ocho ternas de tipo $BBC$, de modo que $k=3$ pues $5\cdot2-3=7<8\le5\cdot3-6=9$. Con $s=2$ se tiene $p=3,q=2$. En las palabras inferiores de la forma de §2 las dos primeras mixtas son consecutivas al principio, aun con una $C$ suelta antes de la última. Para $\beta=4,\gamma=3$ la palabra $LBXXS$ falla en el corte inferior $14$ porque sus cortes vecinos son $12,19$. Con $BLXXS$ ocurre lo mismo. Las inversas fallan en $7$ entre $6,13$. Esto explica por qué en la primera petición conviene admitir la pareja $L$ en otra parte. El ejemplo solo se refiere a esta forma de la entrada.

## 2. Reglas de la tabla

Escribimos $P/R$ para las palabras de $A$ y $B$ en la entrada. En $R$ se comprueban las parejas puras abiertas. Usamos [Dos lados, §1](DOS_LADOS.md). En particular, si para un corte de $R$ hay uno de $P$ con diferencia $i\beta+j\gamma$ y $i,i+j\in\{0,1\}$, la ventana sirve. Las tablas pequeñas admiten este control sumando letras.

Se pueden anteponer $X/X$ y $LS/XX$. Al final se pueden agregar $L/BB$, $S/CC$ y $XX/BBCC$. Si invertimos toda la pila al terminar, las diferencias en cada paso pasan de $\delta$ a $w-\delta$ para la anchura $w$ de ese paso. Cuando la tabla da la orientación opuesta a la solicitada aplicamos esta reflexión.

Salvo una excepción en §4, la cola de $R$ después de las mixtas permite emparejar por adyacencia las letras de cada color dejando a lo sumo una suelta por color. Si $k>0$ la $C$ suelta, de haberla, va al principio de la cola o inmediatamente antes de la última $X$. Estas condiciones bastan por [Cinco tipos sin cota, §5](CINCO_TIPOS_SIN_COTA.md).

## 3. Menos mixtas abajo

Supongamos $k<s$. La fila $(u,v)$ usa $u,v$ mixtas en las dos palabras de la tabla. Se anteponen $k-v$ mixtas comunes. Las mixtas que falten arriba después de eso se completan por pares al final. Después se agregan los pares puros restantes de cada color. Para $p$ o $q$ mayores que los de la columna se elige siempre el mayor valor de la misma paridad que quepa, de modo que estén presentes todas las parejas necesarias junto a las sueltas.

- Si $k=0$, se usa $(1,0)$ para $s=1$, $(2,0)$ para $s$ par y $(3,0)$ para $s\ge3$ impar.
- Si $k>0$ y $s-k$ es impar, usamos $(2,1)$.
- Si $k>0$ y $s-k$ es par, usamos $(2,0)$ para $q$ par y $(3,1)$ para $q$ impar. Con $q$ impar, reponer el prefijo de mixtas comunes en la fila $(2,0)$ podría dejar una $C$ suelta fuera de los dos lugares permitidos.

Cada casilla da $P/R$ y a continuación los índices de los finales de bloques de $P$ que sirven a los cortes sucesivos de $R$, sin el corte inicial.

| $(u,v)$ | $(p,q)=(0,1)$ | $(0,3)$ | $(2,1)$ | $(2,3)$ |
|---|---|---|---|---|
| $(1,0)$ | XC/CC 11 | XCS/CCCC 1123 | LXC/BBCC 1122 | LXCS/BBCCCC 112234 |
| $(2,0)$ | XXC/BCCC 1122 | XXCS/BCCCCC 112234 | LXXC/BBBCCC 112233 | LXXCS/BBBCCCCC 11223345 |
| $(3,0)$ | XXCX/CCBBCC 112234 | XXCSX/CCBBCCCC 11223445 | LXXCX/BBCCBBCC 11223345 | LXXCSX/BBCCBBCCCC 1122334556 |
| $(2,1)$ | XXC/XCC 122 | XXCS/XCCCC 12234 | LXXC/XBBCC 12233 | LXXCS/XBBCCCC 1223345 |
| $(3,1)$ | XXCX/CXBCC 12234 | XXCSX/CXBCCCC 1223445 | XCXXL/CXBCCBB 1233445 | XSCXXL/CXCCBCCBB 122344556 |

| $(u,v)$ | $(1,0)$ | $(1,2)$ | $(3,0)$ | $(3,2)$ |
|---|---|---|---|---|
| $(1,0)$ | BX/BC 12 | BXS/BCCC 1223 | LBX/BBBC 1123 | LBXS/BBBCCC 112334 |
| $(2,0)$ | BXX/BBCC 1223 | BXXS/BBCCCC 122334 | LBXX/BBBBCC 112334 | LBXXS/BBBBCCCC 11233445 |
| $(3,0)$ | BXXX/BBCBCC 122334 | BXXSX/BBCBCCCC 12233445 | LBXXX/BBBBCBCC 11233445 | LBXXSX/BBBBCBCCCC 1123344556 |
| $(2,1)$ | BXX/CXB 123 | BXXS/CXBCC 12334 | XXBL/CXBBB 12234 | SXXBL/CXCCBBB 1223345 |

En particular la tabla de $p$ impar proporciona aquí las dos opciones juntas cuando se piden tres $B$.

## 4. Al menos tantas mixtas abajo como arriba

Sea $l=k-s\ge0$. Tenemos $p\ge l+1$, $q\ge l$. Anteponemos $s-t$ mixtas comunes y reducimos $l$ a $j$ según se indica abajo anteponiendo $(l-j)/2$ copias de $LS/XX$. En la tabla se usa $Y=X^t$ con $t=1,2$. Las dos columnas de índices corresponden a esos valores. Se agregan al final los pares puros sobrantes.

| Paridad de $p$ | $j$ | $P/R$ | $t=1$ | $t=2$ |
|---|---|---|---|---|
| par | 0 | LYC/YBC | 122 | 1233 |
| par | 1 | LYC/YX | 12 | 123 |
| par | 2 | LYCSL/YX CXB | 12345 | 123456 |
| par | 3 | LYCSL/YXXX | 1245 | 12356 |
| impar | 0 | BY/Y | 2 | 23 |
| impar | 0 | YLB/YBB | 122 | 1233 |
| impar | 0 | YSLB/YCCBB | 12233 | 123344 |
| impar | 1 | BYSL/Y CXB | 2234 | 23345 |
| impar | 1 | YSLB/Y CXB | 1233 | 12344 |
| impar | 2 | BYSL/YXX | 234 | 2345 |
| impar | 2 | LBSY/YXX | 134 | 1345 |

Para $p$ par, $j=0$ si $l=0$, $j=1$ si $l=1$, $j=2$ para los positivos pares y $j=3$ para los demás. En las dos primeras filas, si $q\ge3$, se agrega $S/CC$ inmediatamente al final del núcleo antes de completar los demás pares. En las dos siguientes, después de los prefijos quedan al menos cuatro $B$ y tres $C$ puras contando la paridad de cada una. En todos los casos hay lugar para los inventarios de la tabla.

Para $p$ impar, $j=0$ si $l=0$, $j=1$ para impares y $j=2$ para positivos pares. Con $j=0$ usamos $BY/Y$ para la primera petición, agregando $S/CC$ de inmediato si $q\ge2$. Para la alternativa con tres $B$ elegimos $YLB$ si $q=0$ y $YSLB$ si $q\ge2$. Para $j>0$ quedan al menos tres $B$ y dos $C$ puras. La primera fila de cada par da la primera petición y la segunda da la alternativa. En $LBSY$ reflejamos.

**Excepción de la primera fila.** Con $l=0$ y $p$ par, $R$ comienza con $X^k B C$ y continúa en pares. La $C$ suelta queda después de la $B$ suelta. Si el primer paso en orden de borrado mantiene $k$, quitamos esa $B$ y se vuelve al caso ordinario. Si la cantidad de mixtas baja de inmediato, en esa fila puede faltar una pareja pura de $C$, pues la $C$ liberada está separada de la suelta por la $B$. La siguiente retirada quita esa $B$ si todavía hay letras de su color fuera de las mixtas. En efecto, tras la primera bajada las mixtas son $\min(r,k-1)$ cuando quedan $r$ letras de $B$, según [Cinco tipos en tres colores, §2](CINCO_TIPOS_TRES_COLORES.md). Solo se pierde a lo sumo una oportunidad de $CC$ en total.

Para comprobar el margen usamos $H=\#BBC$, $V=\#BCC$. Tenemos $2(H+V)+Z\le bc$. Si $c$ es par, la capacidad normal de $CC$ es al menos $bc/2-H$ y $Z>0$ da la unidad sobrante por integridad. Si $c$ es impar, $q$ impar implica que $k=s$ es par positivo. Por minimalidad de $k$ se tiene $H>b-1$. La cuenta de la referencia anterior da capacidad al menos $b\lfloor c/2\rfloor-H+b-1=bc/2-H+b/2-1$. Como $b\ge k+2\ge4$, alcanza también aquí. Se mantienen todas las activaciones de $BB$. Esto prueba el lema. $\square$

[Revisión independiente](REVISION_ENTRADA_DESIGUAL.md). El [control](control_entrada_desigual.py) comprueba los índices de los testigos y los inventarios de las 58 casillas desarrolladas. [Registro](control_entrada_desigual.log). El ejemplo de §1 sustituye a uno abstracto que no admitía el valor propuesto de $k$.
